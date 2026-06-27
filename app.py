import requests #requests library allows us to fetch data from API
from flask import Flask, request, render_template

cuisine_list = ["African","Asian","American","British","Cajun","Caribbean","Chinese",
                "Eastern+European","European","French","German","Greek","Indian","Irish",
                "Italian","Japanese","Jewish","Korean","Latin+American","Mediterranean",
                "Mexican","Middle+Eastern","Nordic","Southern","Spanish","Thai","Vietnamese"]

diet_list = ["Gluten+Free", "Vegetarian", "Vegan", "Pescetarian", "Ketogenic","Lacto-Vegetarian",
              "Ovo-Vegetarian", "Paleo", "Primal", "Low+FODMAP", "Whole30"]

app = Flask(__name__)
api_key = "..."

@app.route("/", methods=["GET", "POST"]) #python decorator - when they go to root, what to do
def index():
    recipe_data = None
    if request.method=="POST":
        # retrieve search data from form
        query = request.form.get("query")
        ingredients = request.form.get("ingredient")
        cuisine = request.form.getlist("cuisine")
        cuisine = ",".join(cuisine) # convert to correct format for api call
        diet = request.form.getlist("diet")
        print(diet)
        diet = ",".join(diet) # convert to correct format for api call
        print(diet)
        recipe_data = find_recipes(query, ingredients, cuisine, diet) # function returns recipes based on search data

    return render_template("index.html", results=recipe_data, potential_cuisines=cuisine_list, potential_diets=diet_list)

@app.route("/recipes/<recipe_id>")
def recipe_detail(recipe_id):
    recipe_data = get_recipe_details(recipe_id)
    return render_template("recipes.html", results=recipe_data)

def find_recipes(query, ingredients, cuisine, diet):
    number = 9 # maximum number of recipes to return for a specific search result
    recipe_data = requests.get(f"https://api.spoonacular.com/recipes/complexSearch?apiKey={api_key}&query={query}&includeIngredients={ingredients}&number={number}&cuisine={cuisine}&diet={diet}")
    results = []

    if recipe_data:
        for recipe in recipe_data.json()["results"]:
            recipe_id = str(recipe["id"])
            results.append({"recipe_id": recipe_id, "name": recipe["title"].title(), "image_link":recipe["image"]}) #title to ensure format is consistent
        return {"recipes": results, "query": query, "ingredients": ingredients, "cuisine": cuisine, "diet": diet}
    else:
        return "Error"

def get_recipe_details(recipe_id):
    steps = []
    ingredients = []
    recipe_details_data = requests.get(f"https://api.spoonacular.com/recipes/{recipe_id}/analyzedInstructions?apiKey={api_key}").json()
    summary = requests.get(f"https://api.spoonacular.com/recipes/{recipe_id}/information?includeNutrition=false&apiKey={api_key}").json()
    
    if recipe_details_data:
        for step in recipe_details_data[0]["steps"]:
            steps.append(step["step"])
    else:
        steps.append("Instructions unavailable")
    
    if summary:
        for ingredient in summary["extendedIngredients"]:
            ingredients.append(ingredient["original"])
        
        result = {"name":summary["title"].title(), 
                "image":summary["image"],
                "ingredients":ingredients, 
                "steps":steps, 
                "time":summary["readyInMinutes"], 
                "servings":summary["servings"],
                "sourceURL":summary["sourceUrl"], 
                "source_name":summary["sourceName"]}
    
    else:
        result = None

    return result

app.run(host="0.0.0.0", port=80) #run flask on our host, port 80