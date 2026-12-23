---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/tvOS.Remote-allowExitToHome.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/tvOS.Remote-allowExitToHome.html"
source_sha256: dabb5438f486e143da7902e6fc48a92c1c67604163ed2f512fc0a020acf743c9
---

# [Remote](tvOS.Remote.md).allowExitToHome

## Declaration

```csharp
public static bool allowExitToHome;
```

### Description

Configures how `Menu` button behaves on Apple TV Remote.

When set to true, pressing `Menu` on the remote will exit the application and naviagte to the system home screen. When set to false, the current application is responsible for handling a `Menu` press. It's recommended to set this property to true on top level menus of your application. The default setting is false.
