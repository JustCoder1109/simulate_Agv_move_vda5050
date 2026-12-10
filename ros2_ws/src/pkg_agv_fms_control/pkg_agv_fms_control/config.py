from dataclasses import dataclass
import yaml

@dataclass
class MqttBrokerConfig:
    host: str
    port: int
    client_id: str
    username: str
    password: str
    vda_interface: str

@dataclass
class VehicleConfig:
    manufacturer: str
    serial_number: str
    vda_version: str
    vda_full_version: str

@dataclass
class Config:
    mqtt_broker: MqttBrokerConfig
    vehicle: VehicleConfig

def get_config() -> Config:
    """Load configuration from config.yaml file"""
    with open("config.yaml", "r") as f:
        config_dict = yaml.safe_load(f)

    mqtt_broker = MqttBrokerConfig(**config_dict["mqtt_broker"])
    vehicle = VehicleConfig(**config_dict["vehicle"])

    return Config(mqtt_broker=mqtt_broker, vehicle=vehicle)

def main():
    """Print configuration to console"""
    cfg = get_config()
    print(f"Mqtt Broker: {cfg.mqtt_broker}")
    print(f"Vehicle: {cfg.vehicle}")

if __name__ == '__main__':
    main()
