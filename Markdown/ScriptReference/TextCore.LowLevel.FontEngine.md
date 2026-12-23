---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.FontEngine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.FontEngine.html"
source_sha256: 043eeeb932a3071bed4835995a6ae38b09f4c861ca72e333859b1b42ebba942f
---

# FontEngine

class in
UnityEngine.TextCore.LowLevel

## Declaration

```csharp

```

### Description

The FontEngine is used to access data from source font files. This includes information about individual characters, glyphs and relevant metrics typically used in the process of text parsing, layout and rendering.  
  
The types of font files supported are TrueType (.ttf, .ttc) and OpenType (.otf).  
  
The FontEngine is also used to raster the visual representation of characters known as glyphs in a given font atlas texture.

### Static Methods

| Method | Description |
| --- | --- |
| [DestroyFontEngine](TextCore.LowLevel.FontEngine.DestroyFontEngine.md) | Destroy and unload resources used by the Font Engine. |
| [GetFaceInfo](TextCore.LowLevel.FontEngine.GetFaceInfo.md) | Get the FaceInfo for the currently loaded and sized typeface. |
| [GetFontFaces](TextCore.LowLevel.FontEngine.GetFontFaces.md) | Gets the font faces and styles for the currently loaded font. |
| [GetSystemFontNames](TextCore.LowLevel.FontEngine.GetSystemFontNames.md) | Gets the family and style names of the system fonts. |
| [InitializeFontEngine](TextCore.LowLevel.FontEngine.InitializeFontEngine.md) | Initialize the Font Engine and required resources. |
| [LoadFontFace](TextCore.LowLevel.FontEngine.LoadFontFace.md) | Load a source font file. |
| [SetFaceSize](TextCore.LowLevel.FontEngine.SetFaceSize.md) | Set the size of the currently loaded font face. |
| [TryGetGlyphIndex](TextCore.LowLevel.FontEngine.TryGetGlyphIndex.md) | Try to get the glyph index for the character at the given Unicode value. |
| [TryGetGlyphWithIndexValue](TextCore.LowLevel.FontEngine.TryGetGlyphWithIndexValue.md) | Try loading the glyph for the given index value and if available populate the glyph. |
| [TryGetGlyphWithUnicodeValue](TextCore.LowLevel.FontEngine.TryGetGlyphWithUnicodeValue.md) | Try loading a glyph for the given unicode value. If available, populates the glyph and returns true. Otherwise returns false and populates the glyph with the .notdef / missing glyph data. |
| [UnloadAllFontFaces](TextCore.LowLevel.FontEngine.UnloadAllFontFaces.md) | Unloads all currently loaded font faces and removes them from the cache. |
| [UnloadFontFace](TextCore.LowLevel.FontEngine.UnloadFontFace.md) | Unloads current font face and removes it from the cache. |
