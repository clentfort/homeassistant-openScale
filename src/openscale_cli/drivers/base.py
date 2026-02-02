import logging
import asyncio
from abc import ABC, abstractmethod
from bleak import BleakClient, BleakScanner

logger = logging.getLogger(__name__)

class BluetoothCommunication(ABC):
    def __init__(self, address):
        self.address = address
        self.client = None
        self.step_nr = 0
        self.is_stopped = False

    @abstractmethod
    def driver_name(self):
        pass

    @abstractmethod
    async def on_next_step(self, step_nr):
        """
        State machine for the initialization process of the Bluetooth device.
        :param step_nr: the current step number
        :return: False if no next step is available, otherwise True
        """
        pass

    async def connect(self):
        logger.info(f"Connecting to {self.address}...")
        async with BleakClient(self.address) as client:
            self.client = client
            logger.info(f"Connected to {self.driver_name()}")
            await self.run_state_machine()

    async def run_state_machine(self):
        self.step_nr = 0
        self.is_stopped = False
        while not self.is_stopped:
            logger.debug(f"Step Nr {self.step_nr}")
            if await self.on_next_step(self.step_nr):
                self.step_nr += 1
            else:
                break

    async def write_bytes(self, char_uuid, data, response=True):
        logger.debug(f"Writing {data.hex()} to {char_uuid}")
        await self.client.write_gatt_char(char_uuid, data, response)

    async def read_bytes(self, char_uuid):
        logger.debug(f"Reading from {char_uuid}")
        return await self.client.read_gatt_char(char_uuid)

    async def start_notify(self, char_uuid, callback):
        logger.debug(f"Starting notify on {char_uuid}")
        await self.client.start_notify(char_uuid, callback)

    def stop_machine(self):
        self.is_stopped = True

    def resume_machine(self):
        self.is_stopped = False
        # In an async environment, resuming might need a different approach
        # depending on how it was stopped.
