---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-genuineCheckAvailable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-genuineCheckAvailable.html"
source_sha256: d46b3a6b6d7b2204a23f41fc5e57f1f83617a22f5ecc31688eed8a09d9b0b69c
---

# [Application](Application.md).genuineCheckAvailable

## Declaration

```csharp
public static bool genuineCheckAvailable;
```

### Description

Returns true if application integrity can be confirmed.

Otherwise returns false.  
  
**Note**: Use `Application.genuineCheckAvailable` along with [Application.genuine](Application-genuine.md) to verify app integrity. Accessing the [Application.genuine](Application-genuine.md) property is a resource-intensive operation, so do not call it during frame updates or other time-critical code.  
  
This property is only available on Android and iOS platforms. You can use this as part of an anti-piracy check. Refer to [iOS Scripting](../Manual/iphone-API.md) and [Android mobile scripting](../Manual/android-API.md) for more information.
