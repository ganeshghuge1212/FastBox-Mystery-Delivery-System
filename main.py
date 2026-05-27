import json
import math


# Read JSON file

with open("data.json","r") as file:

    data=json.load(file)



# Convert warehouses list → dictionary

warehouses={}

for w in data["warehouses"]:

    warehouses[
        w["id"]
    ]=w["location"]



# Convert agents list → dictionary

agents={}

for a in data["agents"]:

    agents[
        a["id"]
    ]=a["location"]



# Packages

packages=data["packages"]



print(warehouses)

print(agents)

print(packages)



# Distance function

def distance(p1,p2):

    return math.sqrt(

        (p1[0]-p2[0])**2+

        (p1[1]-p2[1])**2

    )



# Find nearest agent

assignment={}


for package in packages:

    warehouse=package[
        "warehouse_id"
    ]

    warehouse_location=warehouses[
        warehouse
    ]


    nearest_agent=""

    minimum=float('inf')


    for agent in agents:

        agent_location=agents[
            agent
        ]


        d=distance(

            agent_location,

            warehouse_location

        )


        if d<minimum:

            minimum=d

            nearest_agent=agent


    assignment[
        package["id"]
    ]=nearest_agent



print(assignment)



# Create report

report={}


for agent in agents:

    report[agent]={

        "packages_delivered":0,

        "total_distance":0

    }



# Delivery simulation

for package in packages:

    aid=assignment[
        package["id"]
    ]

    start=agents[aid]


    warehouse=warehouses[
        package["warehouse_id"]
    ]


    destination=package[
        "destination"
    ]


    d1=distance(
        start,
        warehouse
    )


    d2=distance(
        warehouse,
        destination
    )


    total=d1+d2


    report[aid][
        "packages_delivered"
    ]+=1


    report[aid][
        "total_distance"
    ]+=total



print(report)



# Efficiency

for agent in report:

    package_count=report[
        agent
    ][
        "packages_delivered"
    ]


    total=report[
        agent
    ][
        "total_distance"
    ]


    if package_count>0:

        efficiency=(
            total/package_count
        )

    else:

        efficiency=0


    report[agent][
        "efficiency"
    ]=round(
        efficiency,
        2
    )



# Best agent

best=min(

report,

key=lambda x:
report[x]["efficiency"]

)

report[
    "best_agent"
]=best



# Save report

with open(

    "report.json",

    "w"

) as file:

    json.dump(

        report,

        file,

        indent=4

    )



print("Report created")