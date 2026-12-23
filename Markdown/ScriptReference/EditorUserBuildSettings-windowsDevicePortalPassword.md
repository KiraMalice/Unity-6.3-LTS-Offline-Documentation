---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-windowsDevicePortalPassword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-windowsDevicePortalPassword.html"
source_sha256: 68068c1ce7689420ececfe5b0d7cf07f2bd62eed407f94da351fde32871b95f5
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).windowsDevicePortalPassword

## Declaration

```csharp
public static string windowsDevicePortalPassword;
```

### Description

Specifies the Windows DevicePortal password for the device to deploy and launch the UWP app on when using Build and Run.

This parameter is only necessary if WDP authentication is enabled on the target device, otherwise it can left empty. This string is not saved with the other settings and must be re-entered after the editor is closed.
  
**Note:** This is *not* the Windows logon password but a separate credential specific to DevicePortal. Please refer to the [Microsoft DevicePortal documentation](https://docs.microsoft.com/en-us/windows/uwp/debug-test-perf/device-portal) for more details.
