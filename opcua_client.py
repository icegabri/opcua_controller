import asyncio
from asyncua import Client
from asyncua.ua.uaerrors import UaStatusCodeError


class OPCUAClient:
    def __init__(self, url):
        self.url = url
        self.client = Client(url)
        self.sub = None

    async def connect(self):
        await self.client.connect()
        print("[INFO] Connected to OPC UA server")

    async def disconnect(self):
        if self.sub:
            await self.sub.delete()
        await self.client.disconnect()
        print("[INFO] Disconnected from OPC UA server")

    async def read(self, node):
        """Read the current value of a node."""
        return await node.read_value()

    async def write(self, node, value):
        """Write a value to a node."""
        await node.write_value(value)

    async def create_subscription(self, interval, handler):
        """Create a subscription with a handler instance."""
        self.sub = await self.client.create_subscription(interval, handler)
        return self.sub

    # -----------------------------
    #  Browsing helpers
    # -----------------------------

    async def find_child_by_name(self, parent, name):
        """Return the child node whose BrowseName.Name matches `name`."""
        children = await parent.get_children()
        for ch in children:
            bname = await ch.read_browse_name()
            if bname.Name == name:
                return ch
        return None

    async def get_node_path(self, path, parent=None):
        """
        Navigate a full path like ["DBridge_Data", "DBridge_Doosan", "PLC_PRG"].
        Ignores namespace indexes, so it's robust across servers.
        """
        if parent is None:
            parent = self.client.nodes.objects

        node = parent
        for name in path:
            next_node = await self.find_child_by_name(node, name)
            if next_node is None:
                raise ValueError(f"Node '{name}' not found under {node}")
            node = next_node
        return node
