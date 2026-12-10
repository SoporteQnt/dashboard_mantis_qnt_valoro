import json

import core.config as CF
import requests


class Api():

    def __init__(self):
        # reututliziacion de conexiones para API
        self.session = requests.session()
        self.session.headers.update({"Authorization": CF.API_KEY})

    def consume(self, verb , method, header=None, data=None):
        response = self.session.request(
            verb,
            f"{CF.API_URL}{method}",
            headers = header,
            data = data,
        )
        return response



    def consume_issues(self, filter_id):
        i = 1
        
        while True:  
            endpoint = CF.API_ISSUES_FILTER_CALLER.format(i=i, x=CF.API_MAX_CALL, y=filter_id)

            print(f"iteration: {i}")
            print(endpoint)

            response = self.consume("get", endpoint)

            if response.status_code == 200:
                issues = response.json().get("issues", [])
                if not issues:
                    print(f"result iteration was {response.status_code} but no found data")
                    print(issues)
                    break

                print(f"result iteration was {response.status_code} ({len(issues)} issues)")
                path = CF.API_ISSUES_FILTER_PATH_FILE.format(i=i, f=filter_id)
                with open(path, mode="w", encoding="utf-8") as file:
                    file.write(response.text)

                if len(issues) < CF.API_MAX_CALL:
                    break

                i += 1

            elif response.status_code in (401, 403):
                print(f"result iteration was {response.status_code} check the error with Infrastructure")
                break
            else:
                print(f"result interation was {response.status_code}")
                break