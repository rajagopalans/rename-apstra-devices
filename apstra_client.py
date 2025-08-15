import json
import logging
import os
import pprint

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
logger = logging.getLogger(__name__)


class ApstraClient:
    def __init__(self, base_url, username, port, password, ssl_verify):
        self.auth_token = None
        self.base_url = base_url
        self.username = username
        self.password = password
        self.port = port
        self.ssl_verify = ssl_verify
        self.login()

    def login(self):
        try:
            response = requests.post(
                f"{self.base_url.rstrip('/')}:{self.port}/api/aaa/login",
                json={
                    "username": self.username,
                    "password": self.password
                },
                verify=self.ssl_verify
            )
            response.raise_for_status()
            self.auth_token = response.json().get('token')
            if not self.auth_token:
                logger.exception("No token in authentication response")
                return
            logger.info("Successfully obtained authentication token")
            return
        except Exception as e:
            logger.exception(f"Failed to get auth token: {str(e)}")
            return

    def make_api_request(self, method, endpoint, data=None):
        try:
            url = f"{self.base_url.rstrip('/')}:{self.port}{endpoint}"
            # print(url)
            headers = {'authtoken': self.auth_token}
            response = requests.request(
                method=method,
                url=url,
                json=data,
                headers=headers,
                verify=self.ssl_verify
            )

            if response.status_code == 401:
                self.login()
                if self.auth_token:
                    headers = {'authtoken': self.auth_token}
                    response = requests.request(
                        method=method,
                        url=url,
                        data=data,
                        headers=headers,
                        verify=self.ssl_verify
                    )
            response.raise_for_status()
            if response.text.strip()=="":
                return {}
            else:
                return response.json()
        except Exception as e:
            logger.exception(f"API request failed: {str(e)}")
            raise
