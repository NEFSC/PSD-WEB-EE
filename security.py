# Functions for building dataset-search and scene-search queries
#
# These functions make use of work found at: https://github.com/yannforget/landsatxplore

# Web stack
import requests
import getpass
import json


def ee_login(session):
    """ Logs a user into Earth Explorer after they provide
            their username and password. Returns the session
            with their authorization token imbeded in the
            header.

        SESSION - A session

        Ref. https://github.com/yannforget/landsatxplore/blob/master/landsatxplore/api.py#L90-L104
    """
    username = input("Enter your username:  ")
    password = getpass.getpass("Enter your password:  ")
    payload = {"username": username, "password": password}
    
    url = "https://m2m.cr.usgs.gov/api/api/json/stable/login"
    
    r = session.post(url, json.dumps(payload))
    session.headers["X-Auth-Token"] = r.json().get("data")

    return session