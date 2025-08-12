## Setting Up environment

1.Run below command to create python environment
 ```bash
conda create -p venv python==3.10 -y  
```

2. Create requirements.txt file with required libraries.

3. Activate environment by running below command.
 ```bash
conda activate venv/ 
```
4. Install all libs in requirements.txt using below command.
 ```bash
pip install -r requirements.txt
```
5. Create an .env file with below keys before executing ipynb files. OPENAI_API_KEY="" LANGCHAIN_API_KEY="" LANGCHAIN_PROJECT="" GROQ_API_KEY=""

6. Run 'serve.py' file using below command.
 ```bash
python serve.py 
```