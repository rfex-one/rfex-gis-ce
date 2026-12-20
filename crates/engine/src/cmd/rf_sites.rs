//! RFeX GIS local RF site inventory and schematic sectors.

use std::collections::{HashMap, HashSet};

use rustgis_data::{Coord, Dataset, Field, FieldType, Geometry, GeometryType, Value as Attr};
use rustgis_geom::geodesic_destination;
use rustgis_map::{Ramp, Renderer, Symbol};
use serde_json::{Value, json};

use crate::{CmdResult, CommandSpec, Session};

pub const MAX_BYTES: usize = 8 * 1024 * 1024;
const MAX_CELLS: usize = 10_000;
const SITE_FIELDS: [&str; 5] = ["operator", "site_id", "lat", "lon", "geometry_source"];
const SECTOR_FIELDS: [&str; 4] = ["rat", "azimuth_deg", "hpbw_deg", "radius_m"];
const MAX_RADIUS_M: f64 = 50_000.0;

pub fn commands() -> Vec<CommandSpec> {
    vec![
        CommandSpec::new("rf.importSites", "Import RF Sites CSV", "RF Sites", import)
            .roles(&[])
            .effects(crate::policy::Effects::NONE.with(crate::policy::Effect::Reserved))
            .params(r#"{"text": string, "name"?: string, "zoom"?: bool}"#),
    ]
}

fn import(session: &mut Session, p: &Value) -> CmdResult {
    let text = p.get("text").and_then(Value::as_str).ok_or("RF site CSV text is required")?;
    let name = p.get("name").and_then(Value::as_str).map(str::trim).filter(|n| !n.is_empty()).unwrap_or("RF inventory");
    let name: String = name.chars().take(120).collect();
    let (sites, cells, sectors) = read_csv(text, &name)?;
    let count = cells.features.len();
    let site_count = sites.features.len();
    let sector_count = sectors.features.len();
    let extent = sites.extent().union(&sectors.extent());
    let sectors_id = if sector_count == 0 {
        None
    } else {
        let rows = vec![true; sector_count];
        let renderer = Renderer::unique(&sectors, &rows, "rat", Ramp::Turbo, Symbol::default_for(GeometryType::Polygon, 0))?;
        let id = super::layer::add_dataset(session, sectors);
        if let Some(layer) = session.map_mut().layer_mut(id) {
            layer.renderer = renderer;
        }
        Some(id)
    };
    let cells_id = super::layer::add_dataset(session, cells);
    if let Some(layer) = session.map_mut().layer_mut(cells_id) {
        layer.visible = false;
    }
    let sites_id = super::layer::add_dataset(session, sites);
    session.set_layer_selection(vec![sectors_id.unwrap_or(sites_id)], sectors_id.or(Some(sites_id)));
    if p.get("zoom").and_then(Value::as_bool).unwrap_or(true) {
        session.zoom_to(&extent);
    }
    if sector_count != count {
        session.notify(
            format!("{} cells have no sector geometry because the CSV supplied no sector parameters for them", count - sector_count),
            false,
        );
    }
    Ok(
        json!({"sites": site_count, "cells": count, "sectors": sector_count, "siteLayer": sites_id, "cellLayer": cells_id, "sectorLayer": sectors_id}),
    )
}

fn read_csv(text: &str, name: &str) -> Result<(Dataset, Dataset, Dataset), String> {
    if text.len() > MAX_BYTES {
        return Err("RF site CSV exceeds 8 MiB".into());
    }
    let mut reader = csv::ReaderBuilder::new().from_reader(text.as_bytes());
    let headers = reader.headers().map_err(|e| format!("RF site CSV: {e}"))?.clone();
    let names: Vec<_> = headers.iter().map(|h| h.trim().to_ascii_lowercase()).collect();
    if names.len() > 128 || names.iter().any(|n| n.is_empty()) || names.iter().collect::<HashSet<_>>().len() != names.len() {
        return Err("RF site CSV needs at most 128 distinct, non-empty column names".into());
    }
    let index = |name: &str| names.iter().position(|n| n == name);
    let required = |name: &str| index(name).ok_or_else(|| format!("RF site CSV is missing the {name} column"));
    let operator = required("operator")?;
    let site_id = required("site_id")?;
    let cell_id = required("cell_id")?;
    let lat = required("lat")?;
    let lon = required("lon")?;
    let source = required("geometry_source")?;
    let fields: Vec<_> = names
        .iter()
        .map(|n| {
            Field::new(
                n,
                if matches!(n.as_str(), "lat" | "lon" | "azimuth_deg" | "hpbw_deg" | "radius_m") {
                    FieldType::Double
                } else {
                    FieldType::Text
                },
            )
        })
        .collect();
    let mut sites = Dataset::new(
        format!("{name} - RF sites"),
        GeometryType::Point,
        SITE_FIELDS.iter().filter_map(|n| index(n).and_then(|i| fields.get(i).cloned())).collect(),
    );
    let mut cells = Dataset::new(format!("{name} - RF cells"), GeometryType::Point, fields.clone());
    if index("rf_geometry").is_some() {
        return Err("RF site CSV uses the reserved column rf_geometry".into());
    }
    let mut sector_fields = fields;
    sector_fields.push(Field::new("rf_geometry", FieldType::Text));
    let mut sectors = Dataset::new(format!("{name} - Schematic sectors"), GeometryType::Polygon, sector_fields);
    let mut site_index = HashMap::new();
    let mut cell_keys = HashSet::new();
    let sector_columns = SECTOR_FIELDS.map(index);
    for (i, record) in reader.records().enumerate() {
        if i >= MAX_CELLS {
            return Err("RF site CSV exceeds 10,000 cells".into());
        }
        let number = i + 1;
        let row = record.map_err(|e| format!("RF site CSV record {number}: {e}"))?;
        let invalid = |reason: &str| format!("RF site CSV record {number}: {reason}");
        let cell = |i| row.get(i).unwrap_or_default();
        let value = |i| cell(i).trim();
        let numeric = |i, low, high| value(i).parse::<f64>().ok().filter(|n| (low..=high).contains(n));
        let required_text = [operator, site_id, cell_id, source].map(value);
        if required_text.contains(&"") {
            return Err(invalid("operator, site_id, cell_id and geometry_source are required"));
        }
        let [operator_value, site_value, cell_value, source_value] = required_text;
        let x = numeric(lon, -180.0, 180.0).ok_or_else(|| invalid("longitude must be between -180 and 180"))?;
        let y = numeric(lat, -90.0, 90.0).ok_or_else(|| invalid("latitude must be between -90 and 90"))?;
        let point = Coord::new(x, y);
        let rat = sector_columns.first().copied().flatten().map(value).unwrap_or_default();
        if !rat.is_empty() && !matches!(rat, "2G" | "3G" | "4G" | "5G") {
            return Err(invalid("RAT must be 2G, 3G, 4G or 5G"));
        }
        if !cell_keys.insert((operator_value.to_string(), rat.to_string(), cell_value.to_string())) {
            return Err(invalid("duplicate operator, RAT and cell_id"));
        }
        let mut attrs: Vec<_> = row.iter().map(|v| if v.is_empty() { Attr::Null } else { Attr::Text(v.to_string()) }).collect();
        for (index, number) in [(lon, x), (lat, y)] {
            if let Some(attr) = attrs.get_mut(index) {
                *attr = Attr::Float(number);
            }
        }
        let [rat_col, azimuth_col, beam_col, radius_col] = sector_columns;
        if let Some(attr) = rat_col.and_then(|i| attrs.get_mut(i)) {
            *attr = if rat.is_empty() { Attr::Null } else { Attr::Text(rat.to_string()) };
        }
        for i in [operator, site_id, cell_id, source] {
            if let Some(attr) = attrs.get_mut(i) {
                *attr = Attr::Text(value(i).to_string());
            }
        }
        let has_sector = [azimuth_col, beam_col, radius_col].into_iter().flatten().any(|i| !value(i).is_empty());
        if has_sector {
            let (Some(azimuth_col), Some(beam_col), Some(radius_col)) = (azimuth_col, beam_col, radius_col) else {
                return Err(invalid("sector geometry needs azimuth_deg, hpbw_deg and radius_m"));
            };
            let azimuth = numeric(azimuth_col, 0.0, 360.0).filter(|a| *a < 360.0);
            let beam = numeric(beam_col, 0.1, 359.9);
            let radius = numeric(radius_col, 1.0, MAX_RADIUS_M);
            let (Some(azimuth), Some(beam), Some(radius)) = (azimuth, beam, radius) else {
                return Err(invalid("sector needs azimuth in [0, 360), beamwidth in [0.1, 359.9] and radius in [1, 50000] metres"));
            };
            if rat.is_empty() {
                return Err(invalid("sector geometry needs a RAT"));
            }
            for (index, number) in [(azimuth_col, azimuth), (beam_col, beam), (radius_col, radius)] {
                if let Some(attr) = attrs.get_mut(index) {
                    *attr = Attr::Float(number);
                }
            }
            let ring = sector_ring(point, azimuth, beam, radius)
                .ok_or_else(|| invalid("sectors crossing the antimeridian or reaching a pole are unsupported"))?;
            let mut sector_attrs = attrs.clone();
            sector_attrs.push(Attr::Text("schematic_sector".into()));
            sectors.push(Some(Geometry::Polygon(vec![vec![ring]])), sector_attrs);
        } else {
            for i in [azimuth_col, beam_col, radius_col].into_iter().flatten() {
                if let Some(attr) = attrs.get_mut(i) {
                    *attr = Attr::Null;
                }
            }
        }
        // Keep every cell's fields even when multiple cells share one site point.
        cells.push(Some(Geometry::Point(point)), attrs.clone());
        let key = (operator_value.to_string(), site_value.to_string());
        if let Some((old_point, old_source)) = site_index.get(&key) {
            if *old_point != point || old_source != source_value {
                return Err(invalid("cells at one operator/site_id disagree on coordinates or geometry_source"));
            }
        } else {
            site_index.insert(key, (point, source_value.to_string()));
            sites.push(
                Some(Geometry::Point(point)),
                SITE_FIELDS.iter().filter_map(|n| index(n).and_then(|i| attrs.get(i).cloned())).collect(),
            );
        }
    }
    if cells.features.is_empty() {
        return Err("RF site CSV has no cells".into());
    }
    Ok((sites, cells, sectors))
}

fn sector_ring(point: Coord, azimuth: f64, beam: f64, radius: f64) -> Option<Vec<Coord>> {
    // Walk counterclockwise so the exterior has the expected orientation. Sample the arc
    // every five degrees or less and compute each vertex on the WGS 84 ellipsoid.
    let segments = (beam / 5.0).ceil() as u32;
    let mut ring = vec![point];
    ring.extend(
        (0..=segments).map(|i| geodesic_destination(point, azimuth + beam / 2.0 - beam * f64::from(i) / f64::from(segments), radius)),
    );
    ring.push(point);
    // RustGIS's direct solver keeps longitude continuous around the site, so a ring
    // crossing the antimeridian leaves the canonical WGS 84 longitude interval.
    (point.y.abs() + radius / 110_000.0 < 90.0 && ring.iter().all(|p| (-180.0..=180.0).contains(&p.x))).then_some(ring)
}

#[cfg(test)]
mod tests {
    use super::*;

    const CSV: &str = include_str!("../../../../rfex/examples/synthetic-rf-sites.csv");
    const POINTS: &str = "operator,cell_id,site_id,lat,lon,geometry_source\nDemo,0001,A,16,96,SYNTHETIC_DEMO\n";

    #[test]
    fn imports_selectable_schematic_sectors_with_native_undo() {
        let mut session = Session::new(crate::Project::default());
        let initial_layers = session.map().layers.len();
        let initial_undo = session.undo_depth();
        let result = session.run("rf.importSites", &json!({"text":CSV, "name":"Synthetic"})).unwrap();
        assert_eq!(result["sites"], 2);
        assert_eq!(result["cells"], 4);
        assert_eq!(result["sectors"], 4);
        assert_eq!(session.undo_depth(), initial_undo + 1);
        let layer = session.active_layer.unwrap();
        assert_eq!(result["sectorLayer"], layer);
        let probe = geodesic_destination(Coord::new(96.1323, 16.8391), 20.0, 450.0);
        let hit = session.run("select.atPoint", &json!({"lon":probe.x,"lat":probe.y,"tolerancePx":0})).unwrap();
        assert_eq!(hit["layer"], layer);
        assert_eq!(hit["row"], 0);
        let sectors = &session.map().layer(layer).unwrap().dataset;
        let feature = sectors.features.get(0).unwrap();
        assert_eq!(feature.attrs.get(1), Some(&Attr::Text("0001".into())));
        assert_eq!(feature.attrs.last(), Some(&Attr::Text("schematic_sector".into())));
        assert!(session.map().layer(layer).unwrap().selection.contains(&0));
        assert!(session.undo());
        assert_eq!(session.map().layers.len(), initial_layers + 3);
        assert!(session.undo());
        assert_eq!(session.map().layers.len(), initial_layers);
    }

    #[test]
    fn missing_sector_parameters_keep_cells_and_report_the_gap() {
        let mut session = Session::new(crate::Project::default());
        let mark = session.notice_mark();
        let result = session.run("rf.importSites", &json!({"text":POINTS})).unwrap();
        assert_eq!(result["sites"], 1);
        assert_eq!(result["cells"], 1);
        assert_eq!(result["sectors"], 0);
        assert!(result["sectorLayer"].is_null());
        assert!(session.notices_since(mark).iter().any(|n| n.text.contains("no sector geometry")));
    }

    #[test]
    fn refuses_invalid_rows_without_changing_the_project() {
        let mut session = Session::new(crate::Project::default());
        let before = session.map().layers.len();
        for bad in [
            format!("{POINTS}Demo,0002,A,17,96,SYNTHETIC_DEMO\n"),
            format!("{POINTS}Demo,0001,A,16,96,SYNTHETIC_DEMO\n"),
            format!("{POINTS}Demo,0002,B,NaN,96,SYNTHETIC_DEMO\n"),
            CSV.replace("4G,20,70,900", "4G,20,,900"),
        ] {
            assert!(session.run("rf.importSites", &json!({"text":bad})).is_err());
            assert_eq!(session.map().layers.len(), before);
            assert_eq!(session.undo_depth(), 0);
        }
    }

    #[test]
    fn samples_a_closed_wgs84_sector_and_refuses_wraparound() {
        let center = Coord::new(96.1323, 16.8391);
        let ring = sector_ring(center, 90.0, 60.0, 800.0).unwrap();
        assert_eq!(ring.first(), Some(&center));
        assert_eq!(ring.last(), Some(&center));
        for point in ring.iter().skip(1).take(ring.len() - 2) {
            assert!((rustgis_geom::wgs84_distance_m(center, *point) - 800.0).abs() < 0.001);
            assert!(point.x > center.x);
        }
        assert!(sector_ring(Coord::new(179.999, 0.0), 90.0, 60.0, 800.0).is_none());
    }

    #[test]
    fn round_trips_sectors_through_native_gis_formats() {
        let (_, _, sectors) = read_csv(CSV, "Synthetic").unwrap();
        for ext in ["geojson", "kml", "kmz"] {
            let (bytes, skipped) = rustgis_data::io::write_bytes(&sectors, ext).unwrap();
            assert_eq!(skipped, 0, "{ext}");
            let (reopened, report) = rustgis_data::io::read_bytes(&format!("sectors.{ext}"), &bytes).unwrap();
            assert_eq!(report.skipped, 0, "{ext}");
            assert_eq!(reopened.features.len(), 4, "{ext}");
            assert_eq!(reopened.geometry_type, GeometryType::Polygon, "{ext}");
            let provenance = reopened.fields.iter().position(|f| f.name == "geometry_source").unwrap();
            assert_eq!(reopened.features.get(0).unwrap().attrs.get(provenance), Some(&Attr::Text("SYNTHETIC_DEMO".into())), "{ext}");
        }
    }
}
