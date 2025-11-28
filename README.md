##  DSAShop – Mall Shop Finding System

**DSAShop.py** implements a shop-finding and management system inside a mall.  
It allows users to add, update, and navigate between shops using data structures and graph algorithms.

---

##  Features

###  Shop Management
- Add new shops  
- Delete existing shops  
- Update shop information  

Each shop includes the following attributes:
- **Shop Name** (unique identifier)  
- **Shop Number**  
- **Shop Category**  
- **Location**  
- **Rating**

A **hash table** is used to store these shop details efficiently.

---

##  Connections Between Shops
- Create a connection (edge) between two shops  
- Remove an existing connection  
- View all connected shops

These connections form a **graph structure** of the mall.

---

##  Pathfinding
The system uses:

- **BFS (Breadth-First Search)**  
- **DFS (Depth-First Search)**  

to explore paths between shops or traverse the mall layout.

---

##  Display Options
- Display all shops  
- Display shops by category (fetched directly from the hash table)

##  Installation

### 1. Clone the repository
```bash
git clone https://github.com/<chanuka-007>/<Data Structures Shopping>.git
cd <Data Structures Shopping>


##  Run the Simulation

To start the simulation, run the main script:

```bash
python3 DSAShop.py
