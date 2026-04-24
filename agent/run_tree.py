import json
import time
import os

def load_tree(filepath):
    """Loads the JSON tree and returns it as a dictionary keyed by node ID."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(base_dir, 'tree', filepath)
    
    with open(full_path, 'r') as f:
        return {node['id']: node for node in json.load(f)}

def run_agent(tree):
    current_id = 'START'
    state = {} # Tracks the user's answers and signals
    
    print("\n" + "="*50)
    print(" DT REFLECTION AGENT INITIALIZED ".center(50, "="))
    print("="*50 + "\n")

    while current_id:
        node = tree.get(current_id)
        if not node:
            break
            
        # 1. Display the Node Text
        if node['text']:
            time.sleep(0.5) 
            print(f"\n{node['text']}")

        # 2. Handle Questions (User Input)
        if node['type'] == 'question':
            options = node['options'].split('|')
            for i, opt in enumerate(options, 1):
                print(f"  [{i}] {opt}")
            
            # Get valid input
            choice = 0
            while choice < 1 or choice > len(options):
                try:
                    choice = int(input("\nSelect an option (number): "))
                except ValueError:
                    pass
            
            selected_answer = options[choice - 1]
            state[f"{current_id}.answer"] = selected_answer
            
            # Record signal if present
            if node['signal']:
                state[node['signal']] = state.get(node['signal'], 0) + 1
                
            # Move to the child node
            children = [n for n in tree.values() if n.get('parentId') == current_id]
            if children:
                current_id = children[0]['id']
            else:
                axis = current_id.split('_')[0] 
                current_id = f"{axis}_D2"

        # 3. Handle Decisions (Invisible Routing)
        elif node['type'] == 'decision':
            rules = node['options'].split(';')
            next_target = None
            
            for rule in rules:
                # FIX: Using rsplit(':', 1) ensures we only split at the final colon
                if rule.startswith('answer='):
                    condition, target = rule.rsplit(':', 1)
                    valid_answers = condition.replace('answer=', '').split('|')
                    parent_answer = state.get(f"{node['parentId']}.answer", "")
                    
                    if parent_answer in valid_answers:
                        next_target = target
                        break
                        
                elif rule.startswith('condition='):
                    condition, target = rule.rsplit(':', 1)
                    signal_name, required_val = condition.replace('condition=', '').split('>')
                    
                    if state.get(signal_name, 0) > int(required_val):
                        next_target = target
                        break
            
            current_id = next_target

        # 4. Handle Bridges, Reflections, and Summaries
        elif node['type'] in ['start', 'bridge', 'reflection', 'summary']:
            if node['type'] in ['reflection', 'summary']:
                input("\n[Press Enter to continue...]")
            current_id = node['target']

        # 5. Handle End
        elif node['type'] == 'end':
            print("\nSession Closed. Logging state data...\n")
            break

if __name__ == "__main__":
    try:
        tree_data = load_tree('reflection-tree.json')
        run_agent(tree_data)
    except FileNotFoundError:
        print("Error: Could not find 'reflection-tree.json'. Make sure your folders are set up correctly!")