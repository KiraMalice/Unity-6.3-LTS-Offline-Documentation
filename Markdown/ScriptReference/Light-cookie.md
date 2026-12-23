---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-cookie.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-cookie.html"
source_sha256: 5b750a8048001f7cd7e35f65af95efadf28bb572ec47040aae205b0a36df61a2
---

# [Light](Light.md).cookie

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public Texture cookie;
```

### Description

The cookie texture projected by the light.

[LightType.Point](LightType.Point.md) lights require a cube map texture. If the cookie is a cube map, the light will become a [LightType.Point](LightType.Point.md) light.   
Note that cookies are displayed for pixel ("important") and baked/mixed lights, but not for vertex/SH ("not important") lights.  
Additional resources: [Light component](../Manual/class-Light.md).
