---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PenData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PenData.html"
source_sha256: 543521cb1f795040fac7e034eda89a59fd3b2bd7b40665081b0542384bd70796
---

# PenData

struct in
UnityEngine

/

Implemented in:[UnityEngine.InputLegacyModule](UnityEngine.InputLegacyModule.md)

## Declaration

```csharp

```

### Description

Structure describing the status of a pen event.

The PenData struct is used by Unity to store data relating to a pen event. PenData contains information such as the position, pressure, and tilt of the pen for a given pen input event.

### Properties

| Property | Description |
| --- | --- |
| [contactType](PenData-contactType.md) | Contact type of a pen event, can be pen up, pen down, or no contact. |
| [deltaPos](PenData-deltaPos.md) | The position delta since last pointer event in pixel coordinates. |
| [penStatus](PenData-penStatus.md) | Specifies the state of the pen. For example, whether the pen is in contact with the screen or tablet, whether the pen is inverted, and whether buttons are pressed. |
| [position](PenData-position.md) | Specifies the position of the pen. |
| [pressure](PenData-pressure.md) | How hard pen pressure is applied, normalized between 0 (no pressure) and 1 (maximum pressure). |
| [tilt](PenData-tilt.md) | Specifies the angle of the pen relative to the X and Y axes, expressed in radians. |
| [twist](PenData-twist.md) | Specifies the rotation of the pen around its axis, expressed in radians. |
