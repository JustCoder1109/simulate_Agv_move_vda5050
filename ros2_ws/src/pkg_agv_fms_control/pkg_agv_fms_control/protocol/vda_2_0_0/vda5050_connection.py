class ConnectionState(str, Enum):
    ONLINE = "ONLINE"  # The Connection between AGV and broker is active
    OFFLINE = "OFFLINE"  # The Connection between AGV and broker has gone offline in a coordinated way
    CONNECTION_BROKEN = "CONNECTIONBROKEN"  # The connection between AGV and broker has unexpectedly ended