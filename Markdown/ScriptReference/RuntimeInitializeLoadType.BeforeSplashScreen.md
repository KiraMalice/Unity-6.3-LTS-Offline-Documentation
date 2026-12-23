---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimeInitializeLoadType.BeforeSplashScreen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimeInitializeLoadType.BeforeSplashScreen.html"
source_sha256: b30015735bd82fad673b7320e25e75319c9956b585d76ae593df801f0db16f0e
---

# [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md).BeforeSplashScreen

## Declaration

```csharp

```

### Description

Callback invoked before the splash screen is shown. At this time the objects of the first scene have not been loaded yet.

If the splash screen is turned off, functions using this load type are invoked when the splash screen would have been displayed.  
  
For more info on ordering see [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md).
