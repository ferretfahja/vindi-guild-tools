## **Vindi Bot — Command Reference**
- **Prefix:** `vindi ` (note the trailing space). Example: `vindi addcraft Blacksmithing`
- **Lists:** When a parameter accepts multiple values, separate items with commas: `Blacksmithing,Leatherworking`.
- **Notes:** `ordergather` accepts a JSON-like mapping of item names to quantities.
- **Quotes:** Wrap multi-word item names in quotes, e.g., `"Iron Sword"`.
- **Troubleshooting:** If a command fails, confirm you're using it in the guild where you registered professions.

## **Commands**
- **addcraft <crafting_professions>:** Register one or more crafting professions for your profile. Usage: `vindi addcraft Blacksmithing,Leatherworking`
- **rmcraft <crafting_professions>:** Remove crafting professions from your profile. Usage: `vindi rmcraft Blacksmithing`
- **addgather <gathering_professions>:** Register gathering professions. Usage: `vindi addgather Mining,Herbalism`
- **rmgather <gathering_professions>:** Remove gathering professions. Usage: `vindi rmgather Mining`
- **ordercraft <item> [quantity]:** Place a crafting order (quantity defaults to `1`). Usage: `vindi ordercraft "Iron Sword" 2`
- **ordergather <items>:** Create a gathering order with a mapping of item names to quantities. Usage: `vindi ordergather {"Iron Ore": 10, "Wood": 5}`
- **myorders:** List orders you created. Usage: `vindi myorders`
- **guildorders:** List all open orders for your guild. Usage: `vindi guildorders`
- **acceptcraft <order_id>:** Accept a crafting order. Usage: `vindi acceptcraft 123`
- **acceptgather <order_id>:** Accept a gathering order. Usage: `vindi acceptgather 124`
- **completecraft <order_id>:** Mark a crafting order as completed. Usage: `vindi completecraft 123`
- **completegather <order_id>:** Mark a gathering order as completed. Usage: `vindi completegather 124`

