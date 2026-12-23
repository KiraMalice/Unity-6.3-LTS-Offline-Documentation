---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug-developerConsoleEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug-developerConsoleEnabled.html"
source_sha256: 28e1a878ee3d5bc9782d738909c35852018cef96b023b172d8c07e0c39b29f9f
---

# [Debug](Debug.md).developerConsoleEnabled

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static bool developerConsoleEnabled;
```

### Description

Allows you to enable or disable the developer console.

The developer console is a window that can appear when a development build of your project is running. It is similar to the Console window in the Editor, but appears at runtime. Enabling this property does not immediately make the developer console appear, instead it appears when the first error or assertion is logged. This property is enabled by default in development builds.  
  
Disabling this property when the developer console is open clears the contents of the developer console and hides it. You can check whether the developer console is currently visible, and hide or show it without clearing its contents, by using [Debug.developerConsoleVisible](Debug-developerConsoleVisible.md).
