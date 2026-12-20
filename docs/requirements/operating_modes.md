# EV Charger Operating Modes

Document ID: EVAD-REQ-003
Version: 0.1
Status: Preliminary

## 1. Standby Mode

The charger is energized but does not
command active power transfer.

Control and monitoring functions remain active.

## 2. Grid-to-Vehicle (G2V)

Energy transfers from the AC grid
towards the vehicle battery.

The AC-DC converter regulates the DC link.

The isolated DC-DC converter controls
battery charging current or voltage.

## 3. Vehicle-to-Grid (V2G)

Energy transfers from the battery
towards the AC grid.

The isolated DC-DC converter transfers
energy toward the DC link.

The grid converter controls injected
current according to the selected
grid synchronization and power-control strategy.

## 4. Startup

The startup sequence shall consider:

1. Initial system checks
2. Protection status verification
3. DC-link precharge
4. Grid synchronization
5. Converter enable
6. Controlled power transfer

## 5. Controlled Shutdown

The shutdown sequence shall consider:

1. Reduce commanded power
2. Disable active switching
3. Transition to a safe state
4. Manage stored energy
5. Update system status

## 6. Fault Mode

Fault response shall investigate:

- Overcurrent
- Overvoltage
- Overtemperature
- Grid loss
- Isolation-related faults
- Communication failure

Actual detection thresholds,
response times, and safe-state behavior
require further engineering definition.

## 7. State Transition Validation

Future control models shall verify
permitted transitions between states.

Unexpected or unsafe transitions
shall be rejected or handled safely.