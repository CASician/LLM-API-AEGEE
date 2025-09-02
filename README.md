# LLM wrapper for MyAEGEE API
For now it's just a wrapper. Very basic: ask questions like "what events have been in \*city\* from xx to xx". 
To make it work, make an OpenAi account and get a key to write in ```.env```.

Activate .venv and then ```python main.py``` and ask your question. 

--- 
### Issues of the very first version.


1. it doesn't understand "last event" but understands "first event".
Well it does. For now it's just a phrasing problem "first event of/in 2022" gives no results, but "first event of the year 2022" works as intended. Both with first and last. (although they are always 2 events in the list)
1. when asked about two cities, will only list the events from one
1. doesn't understand countries. 
1. it doesn't process information as in counting events