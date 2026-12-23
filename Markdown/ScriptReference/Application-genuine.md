---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-genuine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-genuine.html"
source_sha256: 7e1dc1ea54452d1aab3d548f479ba778c2326ce3e69f6101439cb19e87e623a9
---

# [Application](Application.md).genuine

## Declaration

```csharp
public static bool genuine;
```

### Description

Returns false if application is altered in any way after it was built.

Otherwise returns true.  
  
**Note**: Use [Application.genuineCheckAvailable](Application-genuineCheckAvailable.md) along with `Application.genuine` to verify app integrity. Accessing the `Application.genuine` property is a resource-intensive operation, so do not call it during frame updates or other time-critical code.  
  
**Android**: Returns false if the package name set in project settings mismatches with package name returned at runtime.  
  
You can use this as an anti-piracy check because it checks if the application was altered after being built. Refer to [iOS Scripting](../Manual/iphone-API.md) and [Android mobile scripting](../Manual/android-API.md) for more information.
