---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.BeginRecordingIfLateLatched.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.BeginRecordingIfLateLatched.html"
source_sha256: bae29ee6e9723f19d1c2eecf1bff16e6a87dca476622a8bce710c7adb5ee993b
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).BeginRecordingIfLateLatched

## Declaration

```csharp
public void BeginRecordingIfLateLatched(Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera where late latch recording is to be enabled. |

### Description

This function enables late latching recording of constant buffer memory locations which are later patched with the latest pose data.
