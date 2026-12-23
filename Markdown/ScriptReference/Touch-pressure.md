---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Touch-pressure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Touch-pressure.html"
source_sha256: 873e2c5791d601bee3423e41cad730afa25bdf78e6430492c6e53d1e38185101
---

# [Touch](Touch.md).pressure

## Declaration

```csharp
public float pressure;
```

### Description

The current amount of pressure being applied to a touch. 1.0f is considered to be the pressure of an average touch. If [Input.touchPressureSupported](Input-touchPressureSupported.md) returns false, the value of this property will always be 1.0f.
