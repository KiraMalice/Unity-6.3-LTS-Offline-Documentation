---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-absoluteURL.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-absoluteURL.html"
source_sha256: 89d99949ed9b2659fcd6fc3a4d9efcafe3bdf47e237b0f1d90a27e7d87a5df0e
---

# [Application](Application.md).absoluteURL

## Declaration

```csharp
public static string absoluteURL;
```

### Description

The URL of the document. For WebGL, this is a web URL. For Android, iOS, or Universal Windows Platform (UWP) this is a deep link URL (Read Only).

**WebGL**: The URL of the document as shown in a browser's address bar.  
  
**Android:** If the application has been launched or activated using an Intent Filter, a deep link (App Link) URL.  
  
**iOS:** If the application has been launched or activated using a URL Scheme or a Universal Link, a deep link (Universal Link) URL.  
  
**UWP:** If the application has been launched or activated using a custom URI scheme, a deep link URL.  
  
**Note**: If the deep link is activated while the application is running [Application.deepLinkActivated](Application-deepLinkActivated.md) delegate is called.
