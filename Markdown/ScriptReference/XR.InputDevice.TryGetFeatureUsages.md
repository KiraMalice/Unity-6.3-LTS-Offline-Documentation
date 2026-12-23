---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevice.TryGetFeatureUsages.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevice.TryGetFeatureUsages.html"
source_sha256: d85c5ae2d299f0387c73180bb04218b51f02261c439ebfc9cb7ac3c291d3b309
---

# [InputDevice](XR.InputDevice.md).TryGetFeatureUsages

## Declaration

```csharp
public bool TryGetFeatureUsages(List<InputFeatureUsage> featureUsages);
```

### Parameters

| Parameter | Description |
| --- | --- |
| featureUsages | A List of [InputFeatureUsage](XR.InputFeatureUsage.md) structures to receive the available features on this device. |

### Returns

**bool**
true if device can be queried; otherwise false.

### Description

Gets a list of all the input feature usages available on this device. For example, "Trigger" or "Device Position".
