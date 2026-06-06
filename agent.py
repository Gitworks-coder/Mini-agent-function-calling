import json
# The deterministic function exposed to the agent
def calculate_total_price(subtotal: float, tax_rate: float = 0.192 -> 
  float:
    """
    Computes the total gross price of an item by applying local business tax.
    """
    return round(subtotal * (1 + tax_rate), 2)
# Agent orchestration layer simulating LLM Tool selection and parsing behavior
def agent_parse_prompt(user_prompt: str):
    print(f"Agent analyzing input prompt: '{user_prompt}'")
    
    # Simulating LLM Intent Classification & Entity Recognition
    if "calculate" in user_prompt.lower() and "price" in user_prompt.lower():
        print("[Intent Detected]: Agent requires external tool: 'calculate_total_price'.")
        
        # Simulating LLM JSON generation for arguments extraction
        extracted_arguments = {
            "subtotal": 5000.0,
            "tax_rate": 0.192
        }
        
        print(f" [LLM Output] Generated Function Call Arguments: {json.dumps(extracted_arguments)}")
        return "calculate_total_price", extracted_arguments
    else:
        print(" [Intent Detected]: No suitable tool found for the current query.")
        return None, None

# 3. Application Runtime Execution Loop
if __name__ == "__main__":
    # Simulated User Input
    user_query = "Can you calculate the price of a device costing 5000 units with a 19.2% tax rate?"
    
    # STEP A: Agent Evaluation and Tool Selection
    tool_name, arguments = agent_parse_prompt(user_query)
    
    # STEP B: Core System Execution (Executing the function requested by the Agent)
    if tool_name == "calculate_total_price":
        print("\n System Runtime: Executing local Python function...")
        tool_output = calculate_total_price(**arguments)
        print(f"Tool Output Received: {tool_output}")
        
        # STEP C: Context Injection & Final Response Synthesis
        print(f"\n Agent Final Synthesis: The total gross amount including taxes is {tool_output} units.")
