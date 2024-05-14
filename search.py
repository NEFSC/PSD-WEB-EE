# Functions for building dataset-search and scene-search queries
#
# These functions make use of work found at: https://github.com/yannforget/landsatxplore


def geojson_for_ee(geojson:dict):
    """ Helper function to build the 'geoJson' value payload
            for the BUILD_SPATIAL_FILTER function.

        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L439-L469
    """
    geojson_payload = {}
    geojson_payload['type'] = geojson['type']
    
    if geojson['type'] == "Polygon":
        geojson_payload['coordinates'] =  geojson['coordinates']
    else:
        print("Your GeoJSON type is not a polygon and therefore is not")
        print("\tsupported at this time. Please supply a polygon!")

    return geojson_payload

def build_cloud_cover_filter(minimum=0, maximum=100, include_unknown=True):
    """ Builds a cloud cover bandpass filter and unknown flag. Include images between
            the minimum and maximum cloud cover percentages as well as those
            where cloud cover has not been precalculated.

        MINIMUM - Minimum cloud cover percentage for your area of interest.
        MAXIMUM - Maximum cloud cover percentage for your area of interest.
        INCLUDE_UNKNON - Include images where cloud cover has not been calculated.

        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L255-L259
        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L523-L539
    """
    cc_payload = {}
    cc_payload["min"] = minimum
    cc_payload["max"] = maximum
    cc_payload["includeUnknown"] = include_unknown
    return cc_payload

def build_spatial_filter(geojson:dict):
    """ Builds a spatial filter by converting GeoJSON to an
            EarthExplorer-ready spatial filter. Expects GeoJSON
            to be in EPSG:4326 since it flips latitude and
            longitude to longitude and latitude.

        Is dependent on the GEOJSON_FOR_EE function above.

        *ONLY SUPPORTS POLYGONS AT THIS TIME*
            Future work should include Points.
            Lines are unlikely to be needed for this work.

        PAYLOAD - A request payload dictionary
        GEOJSON - A GeoJSON string likely loaded by reading in a
            geojson file.

        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L493-L504
        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L439-L469
    """
    spatial_payload = {}
    spatial_payload['filterType'] = "geojson"
    spatial_payload['geoJson'] = geojson_for_ee(geojson)
    
    return spatial_payload

def build_acqusition_filter(start:str, end:str):
    """ Builds a temporal filter using ISO 8601 datetime format.

        START - Start date for data acquisition. At minimum,
            YYYY-MM-DD, but can also be 2020-07-10 15:00:00.000
            which includes hours, minutes, seconds, and milliseconds.
        END - End date in the same format listed for START.

        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L507-L520
    """
    aq_payload = {}
    aq_payload["start"] = start
    aq_payload["end"] = end
    return aq_payload

def build_dataset_filter(acquisition, spatial):
    """ Wrapper function to build DATASET-SEARCH API query
            from acquisition and spatial filter outputs.
            outputs.

        ACQUSITION - Acquisition filter.
        SPATIAL - Spatial filter.

        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L563-L597
    """
    payload = {}
    payload['acquisitionFilter'] = acquisition
    payload['spatialFilter'] = spatial
    return payload

def build_scene_filter(acquisition, spatial, cloud):
    """ Wrapper function to build SCENE-SEARCH API query
            from acquisition, spatial, and cloud filter
            outputs.

        ACQUSITION - Acquisition filter.
        SPATIAL - Spatial filter.
        CLOUD - Cloud cover filter.
        MONTHS - Seasonal filter (month numbers from 1 to 12) # Not used

        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L563-L597
    """
    payload = {}
    payload['acquisitionFilter'] = acquisition
    payload['spatialFilter'] = spatial
    payload['cloudCoverFilter'] = cloud
    return payload