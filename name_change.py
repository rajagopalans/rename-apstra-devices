
import argparse
from apstra_client import ApstraClient
import urllib3
import os
import csv

def read_csv(f):
    with open(f, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        return [r for r in reader]


def make_systems_map(c: ApstraClient, bp_id):
    r = c.make_api_request("GET", f"/api/blueprints/{bp_id}/nodes?node_type=system")
    n = r['nodes']
    m = {}
    for k in n.keys():
        if m.get(n[k]['label']):
            raise (f"duplicate label{n[k]['label']}")
        m[n[k]['label']]=k
    return m

def get_apstra_client():
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    aos_ip = os.environ.get('APSTRA_URL')
    aos_port = os.environ.get('APSTRA_PORT')
    aos_user = os.environ.get('APSTRA_USER')
    aos_pw = os.environ.get('APSTRA_PASS')
    return ApstraClient( base_url=aos_ip, port=int(aos_port), username=aos_user, password=aos_pw, ssl_verify=True)

def set_new_name(c:ApstraClient, bp_id, old_name, new_name):
    c.make_api_request("PATCH", f"/api/blueprints/{bp_id}/system-properties/{sys_map[old_name]}", data ={
        "properties": {
            "label": new_name,
            "hostname":new_name
        }
    })

parser = argparse.ArgumentParser(description="Process some command-line arguments.")
    # Define expected arguments
parser.add_argument('--csv', type=str, help='csv file with comma separated list of old name, new name', required=True)
parser.add_argument('--bp_id', type=str, help='csv file with comma separated list of old name, new name', required=True)

# Parse arguments
args = parser.parse_args()
if not args.csv and not args.bp_id:
    print()
c = get_apstra_client()
name_list = read_csv(args.csv)
bp_id = args.bp_id
sys_map = make_systems_map(c, bp_id)
print(sys_map)
print(name_list)
for n in name_list:
    set_new_name(c, bp_id, n['oldname'], n['newname'])

