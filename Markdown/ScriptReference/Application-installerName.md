---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-installerName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-installerName.html"
source_sha256: b6dbec53818eca6af8139785d72beebfc3bf539460e4e9acf4e2aad044f9f91b
---

# [Application](Application.md).installerName

## Declaration

```csharp
public static string installerName;
```

### Description

Returns the name of the store or package that installed the application (Read Only).

**iOS**: Returns `Apple Store`.  
  
**Android**: Returns the package name of the app that installed the application (for example, `com.android.vending` for Google Play Store). This is not a localized or human-readable store name. The value might be empty or `null` if Unity can't determine the installer (for example, side-loaded installs).  
  
**Other** **platforms**: Returns an empty string.
