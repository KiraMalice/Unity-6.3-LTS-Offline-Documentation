---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DeviceSimulation.TouchEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DeviceSimulation.TouchEvent.html"
source_sha256: 52229e855563bb429488db07723147602a0a2c8c1591b8595efd4cf14b266458
---

# TouchEvent

struct in
UnityEditor.DeviceSimulation

## Declaration

```csharp

```

### Description

Representation of a single touch event coming from a Device Simulator. Subscribe to [DeviceSimulator.touchScreenInput](DeviceSimulation.DeviceSimulator-touchScreenInput.md) to receive these events.

### Properties

| Property | Description |
| --- | --- |
| [phase](DeviceSimulation.TouchEvent-phase.md) | Phase of the touch event. |
| [position](DeviceSimulation.TouchEvent-position.md) | On-screen position of the touch event. The zero point is at the bottom-left corner of the screen in pixel coordinates. |
| [touchId](DeviceSimulation.TouchEvent-touchId.md) | The unique identifier for the touch. Unity reuses identifiers after the touch ends. |
