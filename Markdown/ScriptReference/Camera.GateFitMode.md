---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GateFitMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GateFitMode.html"
source_sha256: da47f042257772d6016eb84da22c8ada5b04e83f5e9b069bda7206e1b0d21216
---

# GateFitMode

enumeration

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

Enum used to specify how the sensor gate (sensor frame) defined by [Camera.sensorSize](Camera-sensorSize.md) fits into the resolution gate (render frame).

### Properties

| Property | Description |
| --- | --- |
| [Vertical](Camera.GateFitMode.Vertical.md) | Fit the resolution gate vertically within the sensor gate. |
| [Horizontal](Camera.GateFitMode.Horizontal.md) | Fit the resolution gate horizontally within the sensor gate. |
| [Fill](Camera.GateFitMode.Fill.md) | Automatically selects a horizontal or vertical fit so that the sensor gate fits completely inside the resolution gate. |
| [Overscan](Camera.GateFitMode.Overscan.md) | Automatically selects a horizontal or vertical fit so that the render frame fits completely inside the resolution gate. |
| [None](Camera.GateFitMode.None.md) | Stretch the sensor gate to fit exactly into the resolution gate. |
