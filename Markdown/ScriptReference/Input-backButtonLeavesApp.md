---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-backButtonLeavesApp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-backButtonLeavesApp.html"
source_sha256: bc005049395a9a98a27bbfd954a658ff6e7deae40e99811b1430ef764c41eec7
---

# [Input](Input.md).backButtonLeavesApp

## Declaration

```csharp
public static bool backButtonLeavesApp;
```

### Description

Should **Back** button quit the application?

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Only usable on Android or Universal Windows Platform (UWP).  
  
By default this property is set to false, which means you're responsible for responding to **Back** button. You can do this by calling [Input.GetKey](Input.GetKey.md) and passing [KeyCode.Escape](KeyCode.Escape.md).  
  
If you set this property to true, clicking the **Back** button:
  
 \* minimizes the application on Android.
  
 \* suspends the application on UWP.
