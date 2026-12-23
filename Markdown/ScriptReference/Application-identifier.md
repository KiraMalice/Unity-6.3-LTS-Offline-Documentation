---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-identifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-identifier.html"
source_sha256: 3ee54c54ea07c041865fea48e03084e7196a41c431d647d7a4f6ec936f1d3995
---

# [Application](Application.md).identifier

## Declaration

```csharp
public static string identifier;
```

### Description

Returns the application identifier at runtime.

- On Apple platforms this is the 'bundleIdentifier' saved in the info.plist file.   
  
- On Android it's the 'package' from the AndroidManifest.xml.   
  
- On Universal Windows platform it's the 'Identity Name' specified in the application manifest.
