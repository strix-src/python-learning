def make_prompt(system_prompt, *user_inputs, **configs):
    print(system_prompt)
    print(configs)
    print(type(user_inputs))
    print(type(configs))
    return system_prompt, user_inputs, configs


result = make_prompt(
        "You are a strict AI agent.",
        "What is overfitting?",
        "What is RedisP",
         temperature=0.7, 
         model="gpt-4"
         )
print(result)
