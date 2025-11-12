import requests as req

def fetch_users():
    # fetching users from public api
    try:
        res = req.get("https://jsonplaceholder.typicode.com/users", timeout=5)
        res.raise_for_status()
        users = res.json();

        if not users:
            raise ValueError("No users found")
            return
        print(f"fetched {len(users)} users)")
        print("\n")
        for index,user in enumerate(users,start=1):
            name = user.get('name', 'temp')
            username = user.get('username', 'temp')
            email = user.get('email', 'temp')
            address = user.get('address', {})
            city = address.get('city', 'temp')

            print(f"User {index}:")
            print(f"Name: {name}")
            print(f"Username: {username}")
            print(f"Email: {email}")
            print(f"City: {city}")
            print("-" * 24)
        print("\n")
        print("Printing only users whose city name starts with the letter 'S'.")
        print("\n")
        required_users = [user for user in users 
                if user.get('address', {}).get('city', '').startswith('S')]

        if required_users:
            for index, user in enumerate(required_users, start=1):
                name = user.get('name', 'temp')
                username = user.get('username', 'temp')
                email = user.get('email', 'temp')
                city = user.get('address', {}).get('city', 'temp')
                    
                print(f"User {index}:")
                print(f"Name: {name}")
                print(f"Username: {username}")
                print(f"Email: {email}")
                print(f"City: {city}")
                print("-" * 24)
        else:
            print("No users found from cities starting with 'S'.")
           


    except req.exceptions.Timeout:
        print("Error: The request timed out.")
    except req.exceptions.ConnectionError:
        print("Error: Internet connection error.")
    except req.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
    except req.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
    except ValueError:
        print("Error: Failed to parse JSON response.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    fetch_users()
