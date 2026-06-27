# Build a Recipe App with Flask

# Project Description

Lacking recipe ideas? Need to use up specific ingredients but not sure how? Have dietary requirements that you struggle to find new recipes for? 🍳

In this tutorial, we will make a recipe finder app that lets you search for recipes based on a search query, ingredients, cuisine, and dietary requirements. When the results are displayed, you can then click on individual recipes to learn how to cook them! 😋

The web app will consist of two main pages:

index.html
- Search bar:
    - Search query input
    - Ingredient input
    - Cuisine dropdown
    - Diet dropdown
    - Submit button
- Results
    - Recipe images
    - Recipe titles

recipes.html
- Recipe name
- Number of servings
- Time to make
- Source and source url
- Ingredient list
- Recipe image
- Method

## What you will learn 📝

Topics covered in this tutorial include:
- APIs
- Flask & Jinja2
- Python
- HTML
- CSS

A beginner's understanding of Python, HTML and CSS is helpful but not required!

# Steps

## Contents
1. Gather your Ingredients: Setup ⚙️
2. Preheat the Oven: Creating Your First Flask Application 📱
3. Prepare the Utensils: Making The First Page 📄
4. Prepare the Ingredients: Get Data from API 🗂️
5. Combine the Ingredients: Display Search Results 💻
6. Put into the Oven: Add Basic Recipe Page 📄
7. Take Out of the Oven: Retrieve Recipe Data 🗂️
8. Season to Taste: Advanced Search Features 🔍
9. Serve nicely: Styling with CSS 🎨
10. Make Dessert: Extra Challenges 🏆


## 1. Gather your Ingredients: Setup ⚙️
There are just a few simple setup steps before starting to code.

### Spoonacular API 🥘

We will be using Spoonacular API to search and access recipe data. To do this, you'll need to sign up to a free plan with your email and come up with a password:

https://spoonacular.com/food-api/console#Dashboard

You will then need to click on the confirmation email, and this should give you access to your account! The section "Profile & API Key" is where you will find the API key that you will need later.

Ok, now let's back up a bit to explain why we've just done this!

### What is an API?

APIs (Application Programming Interfaces) act as bridges between applications, allowing them to communicate smoothly. APIs allow an application to request data or services from another, which can save time when developing an app, as you don't need to reinvent the wheel! 🛞

Spoonacular is a RESTful API (Representational State Transfer API). This enables communication over HTTP. The client sends requests to server endpoints, and the server returns responses such as JSON, XML, and HTML. 💬

APIs use authentication to verify the idnetity of users before they can access the API - this is often done using an API key that is unique to a user. 🔑

It's just like ordering a pizza instead of making one - you want to save time and end up with a better result! The API server has the pizza oven and ingredients - you just need to decide what toppings you want, order it through the API, and the server will make the pizza for you. The pizza then gets delivered to you via the API and it's ready to eat! 🍕😋

Spoonacular API contains thousands of recipes that can be searched for by a wide variety of criteria, as well as many other features that you could explore as an extension to this project.

### What is Flask? 🧪

Flask is a micro web framework written in Python. It is simple and flexible, which allows us to create medium sized web applications with it! In this tutorial, it allows us to handle requests such as from an input form, provides routing to different pages, and renders templates.

Flask decides which function should be run when a client requests a URL, then processes it based on the data provided, and returns a response.

### Flask & Requests Installation

We will be using the Flask and Requests library within Python, so you'll need to install both of these before starting. Ensure the latest version of Python is installed, then open up a terminal and enter the following:

```
pip install flask
pip install requests
```

The libraries should now be installed and ready to go!

### Folders/Files 💾
Create a new folder to store code for this project called `recipe-finder`, and set it up in the following way:

```
recipe-finder/
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   └── recipes.html
└── app.py
```
Below is a brief overview of these files:

`static`: In Flask, static is the default directory for files that do not change dynamically. For example, images, videos, and in this case stylesheets .

`style.css`: This is what will make the web app look nice!

`index.html`: This will form the structure for the search and results page.

`recipes.html`: This will form the structure for individual recipe pages.

`app.py`: This is where our flask app will be written! This code provides the functionality to communicate with the API and render HTML templates to produce an interactive web app.

Now we're ready to start coding! 🖥️

## 2. Preheat the Oven: Creating Your First Flask Application 📱

### Let's Start Coding!
We will be coming back to the other files later, but first we are just looking at app.py. Open this in a code editor (I chose VScode).

### Imports

First, it is important to import any libraries that we'll need throughout the code. Insert the following lines at the start of your blank file:

```python
import requests
from flask import Flask, request, render_template
```

The python `requests` library allows us to fetch data from the API, as it simplifies making HTTP requests into user friendly methods.

`flask` contains a few helpful classes and methods for us to use:
- The `Flask` class: we will use this to create our app instance, which will contain information about the routes and requests on our web app
- The `request` object: this gives you access to incoming request data
- The `render_template` function: this is used to render html web pages with given parameters


### Make flask app:

```python
app = Flask(__name__)
api_key = INSERT_API_KEY_HERE

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

app.run(host="0.0.0.0", port=80)
```
The `Flask` class takes the parameter `__name__`, which specifies the name of the module, which in this case will be `__main__`. Flask uses this to locate resources.

`@app.route` is a python decorator which binds the specified URL to the function that follows. In other words, when the user loads the specified page, the function associated with it will run. `"/"` means that index runs when the user visits the home page.

`render_template("index.html")` renders the content of index.html to the web app


Finally, `app.run(host="0.0.0.0", port=80)` binds the server to all available IP addresses on the host machine, and runs the app.

We will be adding much more to the index function later, but for now, run the app and see what happens!

![blank web page](Screenshots/blank_page.png)

Your app has successfully run! It may not look like much right now, but that's because index.html doesn't contain anything to show just yet.


## 3. Prepare the Utensils: Making The First Page 📄

Now navigate to index.html and write the following code, which will form the basis for our web page:

```html
<!DOCTYPE html>
<html lang="en">

    <head>
        <title>Recipe Finder</title>
        <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
    </head>

    <body>
        <div id="search-bar" class="content-box">
            <h2>Recipe Search</h2>
        </div>
    </body>

</html>
```
This adds a title to the page in the browser, as well as a heading that is contained within the search bar.

Though there's nothing in the file right now, `<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">` connects up the stylesheet to the html file. Flask works out the correct URL for the css file and replaces the expression with this when the page is rendered.

Now run the app again!

![alt text](Screenshots/step3.0.png)

It's looking quite empty right now - don't worry - we're about to add more!


### Adding the input form and taking inputs 

Still in index.html, add the following form within the search-bar div (at this stage we're just adding the search query and search button - more advanced features can be a challenge for later!)

```html
<form method="POST" class="search-form">
	<!--input box for search query-->
	<input type="text" id="query" name="query" placeholder="Search">
	<button type="submit">Search</button>
</form>
```
This creates a text input and a button. The text will be retrieved using its id, so make sure you type this correctly!


Ok, now run the app...

![search box](Screenshots/step3.1.png)

... type something to search for 🍝 ...

![search pasta](Screenshots/step3.2.png)

... and now click search!

![method not allowed](Screenshots/step3.3.png)

Oh.

### Why is the method not allowed?

Well, take another look at app.py, and the index function.
```python
@app.route("/", methods=["GET"]) 
```
This means that the only HTTP method allowed on this page is GET, but we also want it to take inputs!
```python
@app.route("/", methods=["GET", "POST"]) 
```
Adding `"POST"` to the list of methods fixes this input issue, no longer displaying the error message as before.

![search box](Screenshots/step3.4.png)

The thing is, when you search, nothing happens yet. So let's retrieve the data from the API! 🤩

## 4. Prepare the Ingredients: Get Data from API 🗂️

Let's write a function to retrieve recipes from the API! If you're familiar with APIs, take a look at the spoonacular documentation (we're using complex search) and see if you can work out how to get the data we want.

https://spoonacular.com/food-api/docs#Search-Recipes-Complex


```python
def find_recipes(query):
    number = 9 
    recipe_data = requests.get(...)
    results = []
    if recipe_data:
        for recipe in recipe_data.json()["results"]:
            recipe_id = ...
            results.append({"recipe_id": recipe_id, "name": ..., "image_link":...})
        return {"recipes": results, "query": query}
    else:
        return "Error"
```

Otherwise, click below to view the code and explanation!
<details>
<summary>Click to check answer and see explanation</summary>
	
```python
def find_recipes(query):
    number = 9 
    recipe_data = requests.get(f"https://api.spoonacular.com/recipes/complexSearch?apiKey={api_key}&query={query}&number={number}")
    results = []
    if recipe_data:
        for recipe in recipe_data.json()["results"]:
            recipe_id = str(recipe["id"])
            results.append({"recipe_id": recipe_id, "name": recipe["title"].title(), "image_link":recipe["image"]})
        return {"recipes": results, "query": query}
    else:
        return "Error"
```

`number` specifies the number of search results - whilst testing, I recommend keeping this relatively low!

`requests.get` sends a HTTP GET request to the server, querying the API using the parameters apiKey, query, and number.

`if recipe_data` ensures that the data is only processed if data has been returned, if not, an error is returned

The API returns a list of recipes in a json file. `for recipe in recipe_data.json()["results"]:` takes each recipe in turn and extracts the relevant data, adding this to a list containing the results.

Finally, the data is returned.

</details>

Now we can edit the index function to use the `find_recipes` function!

```python
@app.route("/", methods=["GET", "POST"])
def index():
    recipe_data = None
    if request.method=="POST":
        query = request.form.get("query")
        recipe_data = find_recipes(query)

    return render_template("index.html", results=recipe_data)
```
`request.form.get("query")` uses the `request` library to retrieve input data from the form with id "query" - if you remember, this was the id of the input box!

When rendering the page, we also want to send the results so that they can be displayed.


## 5. Combine the Ingredients: Display Search Results 💻

To show data on the screen, we need to somehow access the data we just returned in `render_template` and embed it into the HTML file. This is where Jinja2 comes in!

### Jinja2 Templating

Jinja2 is the default templating engine that Flask uses. This means we can embed Python code within our HTML files! Jinja2 allows us to do cool things like looping through data and displaying dynamic data.

Add the following under  the search-bar `<div>` within index.html

```html
{% if results and results != "Error" %}

	<p id="results-for-text">Showing search results for: {{results.query}}</p>

	<ul id="results-box" class="content-box">
	{% for r in results.recipes %}
		<li class="search-result">
			<a href="" target ="_blank">
				<div class="recipe-img">
					<img src={{r.image_link}} alt={{r.name}}>
					<div class="img-text">{{ r.name }}</div>
				</div>
			</a>
		</li>
	{% endfor %}
      	</ul>
	
{% elif results == "Error" %}
	<p>Error occurred: could not find recipes</p>
{% endif %}
```
First we need to check if any results have been returned that can be displayed to the screen. `{% if results and results != "Error" %}` makes sure that valid results have been returned, which can then be processed.

`<ul>` creates an unordered list of search results. This is the container in which the results will be held.

We then iterate through every search result using `{% for r in results.recipes %}`

`<li>` creates a list element for each result, containing a link, recipe name, and recipe image.

Note: the `<a>` tag doesn't yet contain a url - this will be filled in at the next step. `target = _blank` means that the page will open in a new window when we do create it.

Try running the app - you should now see some recipe suggestions! 

![](Screenshots/step5.0.png)

Unfortunately, it's not much help if you don't know how to make them, so that will be our next step! 🍳

## 6. Put into the Oven: Add Basic Recipe Page 📄

Navigate to `recipes.html` (currently blank), and add in the following code:

```html
<!DOCTYPE html>
<html>
  <head>
      <title>...</title>
      <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
  </head>
<body>
	<div class="content-box">
    	<h1 class="recipe-title">...</h1>
		<h3 class="subheading">...</h3>
    	<p>...</p>
  	</div>

  	<div class="content-box" id="ingredient-box">

		<div id="ingredient-list">
			<h3>Ingredients:</h3>
			<ul>
			...
			</ul>
		</div>

		<img>
  	</div>

	<div class="content-box" id="method">
		<h3>Method:</h3>
		<ol>
		...
		</ol>
		<a href="/">Back</a>
	</div>

</body>
</html>
```

This sets up the structure of all recipe pages, which is where the information retrieved from the API will be placed. 

At the top of the page is a box containing the title (recipe name), a subheading (servings and time), and a paragraph (source). Next there is a box containing a list of ingredients and the recipe image, and finally there is a box containing the method and a button to go back to the previous page.

Now go back to app.py and add the following function:

```python
@app.route("/recipes/<recipe_id>")
def recipe_detail(recipe_id):
    return render_template("recipes.html")
```

`"/recipes/<recipe_id>">` is a dynamic URL that takes in the recipe_id of a page and passes it into the function, as well as including it in the route. For example if the user opens a page `/recipes/30`, the recipe id of 30 will be passed into the function.

Remember the `<a>` tag in `index.html` with no link? We can now link this to the recipe page.

```html
<a href="{{ url_for('recipe_detail', recipe_id=r.recipe_id) }}" target ="_blank">
```

In this case, `url_for` allows the Flask application to load a page based on the recipe id of a result. This is passed into the `recipe_detail` function and loads a page with an address containing the recipe id.

![](Screenshots/step6.0.png)

Now that the basic page is complete, we can add the recipe information!

## 7. Take Out of the Oven: Retrieve Recipe Data 🗂️

Let's write a function that takes in the `recipe_id` and returns the information that we want: name, image, ingredients, method, time to make, servings, source URL, and source name. We also want to create two empty lists to store the recipe steps and ingredients.

```python
def get_recipe_details(recipe_id):
    steps = []
    ingredients = []
    recipe_details_data = ...
    summary = ...
```

To get the correct data, we need to make two API calls: one to get a summary of the recipe, and another to get the steps in the method.

We will be using the following sections of the API:

https://spoonacular.com/food-api/docs#Get-Recipe-Information to get the full recipe instructions (`recipe_details_data`)

https://spoonacular.com/food-api/docs#Get-Analyzed-Recipe-Instructions to get all other information summarising the recipe (`summary`)

See if you can work out how to get the correct data for a set `recipe id`!

```python
recipe_details_data = ...
summary = ...
```

<details>
<summary>Click here for the solution</summary>

```python
recipe_details_data = requests.get(f"https://api.spoonacular.com/recipes/{recipe_id}/analyzedInstructions?apiKey={api_key}").json()
summary = requests.get(f"https://api.spoonacular.com/recipes/{recipe_id}/information?includeNutrition=false&apiKey={api_key}").json()
```
</details>


Next we want to extract the data from the json files. First, we want the steps required to make the recipe. Note that not all recipes have instructions available, in which case we want to notify the user of this error.

```python
if recipe_details_data:
    for step in recipe_details_data[0]["steps"]:
        steps.append(step["step"])
else:
    steps.append("Instructions unavailable")
```
This loops through every step in the instruction list received, then adds the step to a list.

Using the API documentation, see if you can fill in the blanks below to return the rest of the information needed in the recipe page!

```python
    if summary:
        for ingredient in ...:
            ingredients.append(ingredient["original"])
        
        result = {"name": ..., 
                "image": ...,
                "ingredients": ..., 
                "steps": ..., 
                "time": ..., 
                "servings": ...,
                "sourceURL": ..., 
                "source_name": ...}
	print(result) # for testing, remove after this step
    
    else:
        result = None

    return result
```


<details>
<summary>Click here to view the answers!</summary>

```python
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
	    print(result) # for testing, remove after this step
    
    else:
        result = None

    return result
```

Notes: 
- `if summary:` ensures data is only processed if it has been returned from the API
- `.title()` capitalises the first letter of each word

</details>

Now we can call this function from the `recipe_detail` function that is called when a recipe page is visited.

```python
@app.route("/recipes/<recipe_id>")
def recipe_detail(recipe_id):
    recipe_data = get_recipe_details(recipe_id)
    return render_template("recipes.html", results=recipe_data)
```
This provides the recipe data to the web page so it can be displayed!

Now run the app again. Search, and click on a recipe.

![](Screenshots/step7.png)

You should now be able to see the recipe data in the terminal!

![](Screenshots/step7.0.png)

Make sure you now remove the print statement from the code - we don't want this running every time, only for testing!

### Adding Data to the Recipe Page

Now we know that the data retrieval is a success, we can add it to the recipe page! Remember that we already made the outline, so as a challenge try to add the following to the recipe page yourself:

Hint: to access the data from results, use `{{results.Attribute}}`

1. Add recipe name ✏️
    <details><summary>Hint</summary>

    `{{results.name}}`
    </details>
2. Add subheading containing time in minutes and number of servings 🕛
    <details><summary>Hint</summary>
    
    `{{results.servings}} servings  |  {{results.time}} minutes to make`
    </details>
3. Add source name and source url (as a link) in the p tag 📚
    <details><summary>Hint</summary>
    
    `Source: {{results.source_name}} <a href={{results.sourceURL}}>{{results.sourceURL}}</a>`
    </details>

4. Add all ingredients in an unordered list (hint: use a similar method to the results box in index.html) 🗒️
    <details>
    <summary>Hint</summary>

    ```html
    <ul>
        {% for ingredient in results.ingredients %}
            <li>{{ingredient}}</li>
        {% endfor %}
    </ul>
    ```

    </details>
5. Add an image of the recipe 📷
    <details>
    <summary>Hint</summary>

    `src={{results.image}}`

    </details>
6. Add all steps of the method in an ordered list (hint: use a similar method to the results box in index.html) 🥣
    <details>
    <summary>Hint</summary>

    ```html
    {% for step in results.steps %}
			<li>{{step}}</li>
	{% endfor %}
    ```
    </details>

<details>

<summary>Click here for full code and explanation</summary>

```html
<!DOCTYPE html>
<html>
  <head>
      <title>{{results.name}}</title>
      <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
  </head>
<body>
	{% if results %}

	<div class="content-box">
    	<h1 class="recipe-title">{{results.name}}</h1>
		<h3 class="subheading">{{results.servings}} servings  |  {{results.time}} minutes to make</h3>
    	<p>Source: {{results.source_name}} <a href={{results.sourceURL}}>{{results.sourceURL}}</a></p>
  	</div>

  	<div class="content-box" id="ingredient-box">

		<div id="ingredient-list">
			<h3>Ingredients:</h3>
			<ul>
			{% for ingredient in results.ingredients %}
				<li>{{ingredient}}</li>
			{% endfor %}
			</ul>
		</div>

		<img src={{results.image}}>
  	</div>

	<div class="content-box" id="method">
		<h3>Method:</h3>
		<ol>
		{% for step in results.steps %}
			<li>{{step}}</li>
		{% endfor %}
		</ol>
		<a href="/">Back</a>
	</div>
	{% else %}
	<p>Could not find recipe details</p>
	<a href="/">Back</a>
	{% endif %}

</body>
</html>
```

Remember that we provided the recipe data to this page in a parameter called results. This means that you can access the data using `results.AttributeName`. Like when creating the recipe list in `index.html`, we can use Jinja templating to loop through every step in the recipe, and each ingredient in the ingredient list.



</details>

Now try running your application - you can now view specific recipes and read how to make them! 

![](Screenshots/step8.0.png)
![](Screenshots/step8.1.png)

Congratulations! You have a working web app 🤩🎉🥳


You could stop here if you like, but let's try to add some more features 😎

## 8. Season to Taste: Advanced Search Features 🔍

What if you have some ingredients that need using up, but no inspiration of what to cook? Or maybe you fancy a specific cuisine? Or do you need to find a dish that suits your dietary requirements?

Spoonacular API offers a wide range of search criteria, so have an explore and see which you'd most like to include!

https://spoonacular.com/food-api/docs#Search-Recipes-Complex

Below, we're going to add a way to search by ingredient, cuisine, and diet - but feel free to add more if you want!

The allowed cuisines and diets for the search are as follows:

```python
cuisine_list = ["African","Asian","American","British","Cajun","Caribbean","Chinese",
                "Eastern+European","European","French","German","Greek","Indian","Irish",
                "Italian","Japanese","Jewish","Korean","Latin+American","Mediterranean",
                "Mexican","Middle+Eastern","Nordic","Southern","Spanish","Thai","Vietnamese"]

diet_list = ["Gluten+Free", "Vegetarian", "Vegan", "Pescetarian", "Ketogenic","Lacto-Vegetarian",
              "Ovo-Vegetarian", "Paleo", "Primal", "Low+FODMAP", "Whole30"]
```

Let's define these within our `app.py` file. We need the home page to access these lists, so lets change the `index` function to allow this:

```python
return render_template("index.html", results=recipe_data, potential_cuisines=cuisine_list, potential_diets=diet_list)
```
This means that alongside the results of a search, the `index.html` page is also given a list of allowed cuisines and diets - we will be making these into dropdown menus.

Now, lets add these new features to the search bar (just under the query input)

```html
<input type="text" id="ingredient" name="ingredient" placeholder="Ingredients">
<!--dropdown menu for cuisines-->
<select name="cuisine" id="cuisine" multiple>
	{% for c in potential_cuisines %}
		<option value={{c}}>{{c}}</option>
	{% endfor %}
</select>
```
This creates a text input for ingredients, which should be separated by commas if more than one, and a dropdown menu for cuisines. Remember that `potential_cuisines` holds the list defined in our python code, which is looped through until all options are added. Note that `multiple` allows more than one option to be selected (windows: hold ctrl, mac: hold cmd)

Now see if you can add a dropdown for `diet` using `potential_diets`!

<details>
<summary>Click here to reveal the answer</summary>

```html
<!--dropdown menu for diet-->
<select name="diet" id="diet" multiple>
	{% for d in potential_diets %}
		<option value={{d}}>{{d}}</option>
	{% endfor %}
</select>
```
</details>

---
The form is now complete! Let's update the index function:

```python
@app.route("/", methods=["GET", "POST"])
def index():
    recipe_data = None
    if request.method=="POST":
        query = request.form.get("query")
        ingredients = request.form.get("ingredient")
        cuisine = request.form.getlist("cuisine")
        cuisine = ",".join(cuisine)
        diet = request.form.getlist("diet")
        diet = ",".join(diet)
        recipe_data = find_recipes(query, ingredients, cuisine, diet)

    return render_template("index.html", results=recipe_data, potential_cuisines=cuisine_list, potential_diets=diet_list)
```

Note that if there is more than one element provided for a parameter the API expects them to be separated by commas. This means that the cuisine and diet dropdown data must be converted into a list (`request.form.getlist("cuisine")`) then joined using commas (`",".join(cuisine)`)

Finally, let's update the `find_recipes` function to include the new search data and make a small update to `index.html`

```python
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
```

Remember to update the results line in `index.html` as well!

```html
<p id="results-for-text">Showing search results for: {{results.query}}, {{results.ingredients}}, {{results.cuisine}}, {{results.diet}}</p>

```

It's time to run the app again!

![](Screenshots/step9.0.png)

![](Screenshots/step9.1.png)

![](Screenshots/step9.2.png)

Our added features are working! This allows you to search by any or all of the criteria.

## 9. Serve nicely: Styling with CSS 🎨

We may well have all the functionality now, but it still doesn't look very nice - but that's about to change! Remember the link to the stylesheet that we added to both html files?

### CSS
CSS (Cascading Style Sheets) is a language used to determine the presentation and styling of a html page. We can use it to determine the colours of text and backgrounds, the layout of elements, add borders, and many more features.

If you want your page to look like mine, follow the instructions below - if not, feel free to create your own stylesheet! I've kept mine quite minimalist, so you may want to add more complicated styles -just make sure that you use the correct classes and ids to access each element. All code needs to go within `style.css` in order to be properly linked to both pages.

### Both Pages

This sets up basic styling for both pages of the website, including fonts, colours, alignment, and image borders. If you want to use a background image, download the following file and save it in the static folder as `bg.jpg`.

![](static/bg.jpg)

```css
body {
    background-image: url("bg.jpg");
    background-size:50%;
    background-repeat: repeat;
    font-family: Arial, sans-serif;
    text-align: center;
    color: #FFEDDF;
}

img {
    width: 100%;
    border-radius: 10%;
    aspect-ratio: 1 / 1;
    object-fit: cover;
}

ul {
    list-style-type: none;
}

a{
    color:#DCEDC8
}

a:hover{
    color:#74A12E;
}

.content-box {
    width: 70vw;
    background: #86615C;
    padding: 20px;
    margin: 40px auto 0 auto;
    border-radius: 10px;
    box-sizing: border-box;
    color:#FFEDDF;
}
```

### Search Bar
This styles the input form, changing the borders, colours, and formatting of elements.

```css
.search-form {
    display: flex;
    flex-direction: row;
    width: 100%;
    box-sizing: border-box;
}

#search-bar {
    flex-direction: column;
}

#search-bar input {
    border: none;
    padding: 20px;
    border-radius: 6px;
    font-size:16px;
    min-width:0;
    margin-right: 10px;
}

#search-bar button {
    background: white;
    cursor: pointer;
    border: none;
    padding: 20px;
    border-radius: 6px;
    font-size:16px;
    min-width:0;
    margin-right: 10px;
}

#search-bar button:hover {
    background: #DCEDC8;
}

#search-bar select {
    border-radius:6px;
    margin-right:10px;
}
```

### Results Box
The following styles the results box and results. Note that `::after` adds a transparent black box over the images that appear in the results. If hovered over, this then darkens to create a darkening hover effect. 

```css
#results-for-text {
    color: #170F11
}

#results-box {
    flex-direction: row;
    flex-wrap:wrap;
    justify-content:center;
}

.search-result {
    display:inline-block;
    width:32%;
}

.recipe-img {
    position:relative;
}

.recipe-img::after{
    content: "";
    position: absolute;
    inset: 0;
    background: rgba(0,0,0,0); /* transparent by default */
    transition: background 0.3s ease;
    border-radius: 10%;
    z-index:1;
}

.recipe-img:hover::after{
    background: rgba(0,0,0,0.3);
}

.img-text {
    position:absolute;
    top:50%;
    left:50%;
    transform:translate(-50%,-50%);
    text-decoration:none;
    color:#FFEDDF;
    text-shadow: -1px -1px 0 #170F11, 1px -1px 0 #170F11, -1px 1px 0 #170F11, 1px 1px 0 #170F11;
    font-weight:bold;
    z-index: 2;
}
```

### Recipe Details Page

This determines the styling of the recipe page, including the ingredients box, image, and method.

```css
#ingredient-box {
    display:flex;
    gap:30px;
    text-align:left;
}

#ingredient-box ul{
    list-style-type:circle;
}

#ingredient-box img{
    display:inline-block;
    width:40%;
}

#ingredient-list{
    display:inline-block;
    width:50%;
}

#method {
    text-align:left;
}
```

Let's run the app to see our new styling!

Search bar
![Search bar](Screenshots/step10.0.png)

Results
![Results](Screenshots/step10.1.png)

Hovering over an image
![Hovering over an image](Screenshots/step10.2.png)
Recipe page ingredients
![Recipe page ingredients](Screenshots/step10.3.png)
Recipe page method
![Recipe page method](Screenshots/step10.4.png)

Congratulations! You have a finished app! 😊


## 10. Make Dessert: Extra Challenges 🏆

Some extra challenges for you to try:
- Change the stylesheet to create a different look
- Improve validation e.g. if maximum API calls have been reached or if not recipes can be found
- Change the backend to more securely store the API key
- Add other search features e.g. time to make, allergens
- Use other features of the API e.g. display a random food joke on the search page
- Save recipes to a favourites list and recommend similar recipes

# Conclusion

[![Watch the video](Screenshots/step10.2.png)](Screenshots/Recipe%20Finder.mp4)

Take a moment to reflect on what you've learnt in this project and whether there are any features you'd like to add. I've included a few extra challenges you could complete, but there are many more you could add.

Hope you enjoyed this project and learnt something new!


## Additional Resources

Flask Documentation
https://flask.palletsprojects.com/en/stable/

Jinja2 Documentation
https://jinja.palletsprojects.com/en/stable/templates/

Spoonacular Documentation
https://spoonacular.com/food-api/docs