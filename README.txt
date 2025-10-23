Credit to: https://github.com/neo4j-graph-examples/movies for the movies-50 dataset.

I used Neo4J desktop version to make this, so I'll provide a quick guide on how to get it open in that.

Download the applesales.dump or movies-50.dump file and then open the desktop app. 

You're going to create a new instance. You can name it whatever you want, but I named mine Neo4JPeerLearning if you want to be consistent. I used the latest version 2025.09.0, and my password was just 'password', but you can probably pick a different one if you want as well.

Once you have the instance created, make sure it isn't running as it won't let you import the dump if it is. 

Once the instance is stopped, click on the 3 dots in the top right of the instance you just made on the Local Instances screen, and you should see the option to load a database from a file. Select the dump file and let it import. 

Afterward, if you click the dropdown menu that says database right beneath your instance, you'll see the name of the database you imported, neo4j, and system. 

You can delete neo4j, and you probably should - this is the default database that is created when your instance starts for the first time, but all of the data will be in whichever you imported, so there's no need for it.

Start the instance and under the Query tool, make sure you have the correct instance and database selected at the top (if you didn't delete neo4j, it'll probably default to that and you won't see anything). If everything is setup properly, you should see all of your data.

To use the Python script, simply run it in your computers terminal while the database instance is started on the Neo4J desktop app. You may have to edit the username and password, as well as the database_name in the script if yours are different than mine. You should see it output that it has connected and then you'll be able to enter your Cypher commands. Enter them all on one line, there's no newline detection! (I ONLY TESTED THIS ON THE MOVIE DATASET, I'M UNSURE OF HOW WELL IT WILL WORK ON THE APPLE DATASET.)