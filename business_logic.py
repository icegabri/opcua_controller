import asyncio

class SubHandler:
    def __init__(self, opcua):
        self.opcua = opcua
        self.nodes = {}

    def register_nodes(self, nodes):
        """Keep track of nodes for command writing."""
        self.nodes.update(nodes)

    def datachange_notification(self, node, val, data):
        print(f"[SUB] {node}: {val}")

        # Example: stop machine if robot error
        if "RobotError" in node.nodeid.to_string() and val is True:
            print(">>> Robot error → stopping machine")
            asyncio.create_task(self.opcua.write(self.nodes["stop_cmd"], True))

    async def send_robot_action(self, action_code: int, coords: tuple = None):
        """Send command to robot via OPC UA variables."""
        if "robot_action" not in self.nodes:
            print("Robot action node not registered!")
            return

        print(f">>> Sending robot action {action_code}")
        await self.opcua.write(self.nodes["robot_action"], action_code)

        if coords and "robot_coords" in self.nodes:
            print(f">>> Sending robot coords {coords}")
            await self.opcua.write(self.nodes["robot_coords"], list(coords))
