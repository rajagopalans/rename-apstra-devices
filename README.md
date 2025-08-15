# rename-apstra-devices
This is a simple python script that can be used to rename devices in apstra
It accepts a csv file.
It will not commit changes.
The script needs python3+ to work.

### Fill out list.csv
It is of format
oldname,newname
name1,name2
name3,name4

The device with label name1 will have its label and hostname set to name2
The device with label name3 will have its label and hostname set to name4.

### Set up access to python
Fill out apstra_setup.sh

$ source apstra_setup.sh

### Call python script 
$ python3 name_change.py --csv list.csv --bp_id evpn-vex-virtual
