
class Component:
    def __init__(self,fields):
        try:
            self.component_id = fields[0]
            self.type = fields[1]
            self.performance_score = int(fields[2])
            self.cost = int(fields[3])
        except (IndexError, ValueError):
            raise ValueError(f"Invalid component data: {' '.join(fields)}")
    
class CPU(Component):
    def __init__(self, fields):
        try: 
            super().__init__(fields)
            self.socket = fields[4]
            self.TDP = int(fields[5])
        except (IndexError, ValueError):
            raise ValueError(f"Invalid CPU specs: {' '.join(fields)}")

        
class Motherboard(Component):
    def __init__(self, fields):
        super().__init__(fields)
        self.socket = fields[4]
        self.RAM_type = fields[5]
    
class GPU(Component):
    def __init__(self, fields):
        super().__init__(fields)
        self.memory_type = fields[4]
        self.TDP = int(fields[5])
        
class RAM(Component):
    def __init__(self, fields):
        super().__init__(fields)
        self.RAM_type = fields[4]
        self.capacity = fields[5]
        
class PSU(Component):
    def __init__(self, fields):
        super().__init__(fields)
        self.wattage = int(fields[4])
        self.efficiency_rating = fields[5]

component_fields ={"CPU": CPU, "Motherboard": Motherboard, "GPU": GPU, "RAM": RAM, "PSU": PSU}

B = 1500 # the total budget
P = int(input("Enter the number of components"))

component_inventory={}
for i in range(P):
    fields = input("Enter the Build Kit line Format").split()
    component_type = fields[1]
    component = component_fields[component_type](fields)
    component_inventory[fields[0]] = component
    
K = int(input("Enter the number of Kits")) 

best_score = 0
best_kit = "NONE"

for _ in range(K):
    data = input().split()
    kit_id, cpu_id, mobo_id, gpu_id, ram_id, psu_id = data

    # Check that all components exist
    if any(cid not in component_inventory for cid in [cpu_id, mobo_id, gpu_id, ram_id, psu_id]):
        continue  # Skip invalid kit

    cpu = component_inventory[cpu_id]
    mobo =component_inventory[mobo_id]
    gpu = component_inventory[gpu_id]
    ram = component_inventory[ram_id]
    psu = component_inventory[psu_id]

    # Calculate total cost and score
    total_cost = cpu.cost + mobo.cost + gpu.cost + ram.cost + psu.cost
    total_score = cpu.performance_score + mobo.performance_score + gpu.performance_score + ram.performance_score + psu.performance_score

    # Budget check
    if total_cost > B:
        continue

    # Compatibility rules
    if cpu.socket != mobo.socket:
        continue
    if ram.RAM_type != mobo.RAM_type:
        continue
    if psu.wattage < (cpu.TDP + gpu.TDP + 50):
        continue

    # Check if best so far
    if total_score > best_score:
        best_score = total_score
        best_kit = kit_id

# -------------------------------
# Output result
# -------------------------------
print(f"Maximum Score: {best_score}")
print(f"Best Build: {best_kit}")   