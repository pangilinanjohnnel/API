import requests

base_url="https://pokeapi.co/api/v2/"

def get_pkmn(name):
    url=f"{base_url}/pokemon/{name}"
    response=requests.get(url)
    print(response)

    if response.status_code == 200:
        pkmn_data=response.json()
        return pkmn_data

    else:
        print("failed to retrieve data")
        return None

pkmn_name=input("Enter pokemon name: ")
pkmn_info=get_pkmn(pkmn_name)

if pkmn_info:
    print(f"Name: {pkmn_info["name"]}")
    print(f"Id: {pkmn_info["id"]}")
    print(f"Height: {pkmn_info["height"]:.1f} m")
    print(f"Weight: {pkmn_info["weight"]:.1f} kg")




