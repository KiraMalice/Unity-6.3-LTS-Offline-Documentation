---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font.CreateDynamicFontFromOSFont.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font.CreateDynamicFontFromOSFont.html"
source_sha256: 1c4a7b171cde5ee3d4f967948ee60ad0b0d9493be51f546c54ded07ddd73e4a1
---

# [Font](Font.md).CreateDynamicFontFromOSFont

## Declaration

```csharp
public static Font CreateDynamicFontFromOSFont(string fontname,
int size);
```

## Declaration

```csharp
public static Font CreateDynamicFontFromOSFont(string[] fontnames,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fontname | The name of the OS font to use for this font object. |
| size | The default character size of the generated font. |
| fontnames | Am array of names of OS fonts to use for this font object. When rendering characters using this font object, the first font which is installed on the machine, which contains the requested character will be used. |

### Returns

**Font**
The generate Font object.

### Description

Creates a Font object which lets you render a font installed on the user machine.

CreateDynamicFontFromOSFont creates a font object which references fonts from the OS. This lets you render text using any font installed on the user's machine. See [GetOSInstalledFontNames](Font.GetOSInstalledFontNames.md) for getting names of installed fonts at runtime, which can be used with this function.
