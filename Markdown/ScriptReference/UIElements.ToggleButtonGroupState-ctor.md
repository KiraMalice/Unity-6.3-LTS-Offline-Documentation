---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ToggleButtonGroupState-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ToggleButtonGroupState-ctor.html"
source_sha256: ff7f6bf5d19119abda8839348a489b6cbca31515c3c4dae89545145a490d2078
---

# ToggleButtonGroupState Constructor

## Declaration

```csharp
public ToggleButtonGroupState(ulong optionsBitMask,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| optionsBitMask | A bit value where each bit represents the binary state of the corresponding button. |
| length | The number of toggle button options. |

### Description

Constructs a ToggleButtonGroupState.

The maximum number of toggle button options allowed is 64. Exceeding this number will throw an ArgumentOutOfRangeException.
