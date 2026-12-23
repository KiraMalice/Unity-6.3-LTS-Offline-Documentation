---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-isMobilePlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-isMobilePlatform.html"
source_sha256: a274aa64066bdd6daf8b8280bcfea4f6df144278e6e81d2d808481f1920988d0
---

# [Application](Application.md).isMobilePlatform

## Declaration

```csharp
public static bool isMobilePlatform;
```

### Description

Identifies whether the current Runtime platform is a known mobile platform.

Currently this returns true if the application is running on Android, iOS, or WSA. When targeting WebAssembly and running in a web browser, this property might return "true" or "false", depending on whether the current browser is running on a mobile device. Due to privacy and anonymization reasons, this property might not always report accurate information on all web browsers.  
  
**Note**: On Universal Windows Platform, tablets are treated as desktop machines, therefore, this property returns true only when running on phones and IoT device family devices.
