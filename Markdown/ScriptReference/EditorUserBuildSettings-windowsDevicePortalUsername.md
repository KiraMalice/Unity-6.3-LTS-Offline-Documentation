---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-windowsDevicePortalUsername.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-windowsDevicePortalUsername.html"
source_sha256: d72e8db3741b8d602d64edde3eb4e04f8bde73e44de1ec5460ad76c1ab954582
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).windowsDevicePortalUsername

## Declaration

```csharp
public static string windowsDevicePortalUsername;
```

### Description

Specifies the Windows DevicePortal username for the device to deploy and launch the UWP app on when using Build and Run.

This parameter is only necessary if WDP authentication is enabled on the target device, otherwise it can left empty.
  
**Note:** This is *not* the Windows logon user but a separate credential specific to DevicePortal. Please refer to the [Microsoft DevicePortal documentation](https://docs.microsoft.com/en-us/windows/uwp/debug-test-perf/device-portal) for more details.
