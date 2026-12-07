import requests

# Запрос POST
base_url = "https://petstore.swagger.io/v2/pet"
pet_id = 1213
pet_data = {
  "id": pet_id,
  "category": {
    "id": 0,
    "name": "string"
  },
  "name": "Pesik",
  "photoUrls": [
    "string"
  ],
  "tags": [
    {
      "id": 0,
      "name": "string"
    }
  ],
  "status": "available"
}

response = requests.post(base_url, json=pet_data)

print(response.status_code)
print(response.json())

# Запрос GET
get_url = f"{base_url}/{pet_id}"
response_get = requests.get(get_url)
print(response.status_code)
print(response_get.json())

# Запрос PUT
pet_put_payload = {
  "id": pet_id,
  "category": {
    "id": 0,
    "name": "string"
  },
  "name": "Barbos",
  "photoUrls": [
    "string"
  ],
  "tags": [
    {
      "id": 0,
      "name": "string"
    }
  ],
  "status": "sold"
}

response_put = requests.put(base_url, json=pet_put_payload)

print(response_put.status_code)
print(response_put.json())

# Запрос DELETE
delete_url = f"{base_url}/{pet_id}"
response_delete = requests.delete(delete_url)
print(response_delete.status_code)
