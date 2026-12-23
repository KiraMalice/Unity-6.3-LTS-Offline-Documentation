---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-deviceModel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-deviceModel.html"
source_sha256: 159d6bb9000ccb2418f12cb0c91cf2fd6591a3e2f6ecdc17dfd74dd6793a8947
---

# [SystemInfo](SystemInfo.md).deviceModel

## Declaration

```csharp
public static string deviceModel;
```

### Description

The model of the device (Read Only).

Exact format of model name is operating system dependent.

- **Windows:** "Model (Manufacturer)" (e.g. `Latitude 7480 (Dell Inc.)`)
- **macOS:** "HardwareModelIdentifier" (e.g. `MacBookPro18,1` or `iMac21,1`)
- **Linux:** `PC`
- **WebGL:** "BrowserName Version" (e.g. `Chrome 120.0.0.0`)
- **QNX:** `SoC`

The returned value will usually be similar to the one shown in the operating system's "About Device" or "System Information" screen.  
  
Additional resources: [deviceType](SystemInfo-deviceType.md).
