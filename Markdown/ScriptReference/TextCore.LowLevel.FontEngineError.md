---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.FontEngineError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.FontEngineError.html"
source_sha256: 1fe9d082ef470d7027b540601b23fd125c4e569f8841683b8cb01e4e46567593
---

# FontEngineError

enumeration

## Declaration

```csharp

```

### Description

Error code returned by the various FontEngine functions.

### Properties

| Property | Description |
| --- | --- |
| [Success](TextCore.LowLevel.FontEngineError.Success.md) | Error code returned when the function was successfully executed. |
| [Invalid\_File\_Path](TextCore.LowLevel.FontEngineError.Invalid_File_Path.md) | Error code returned by the LoadFontFace function when the file path to the source font file appears invalid. |
| [Invalid\_File\_Format](TextCore.LowLevel.FontEngineError.Invalid_File_Format.md) | Error code returned by the LoadFontFace function when the source font file is of an unknown or invalid format. |
| [Invalid\_File\_Structure](TextCore.LowLevel.FontEngineError.Invalid_File_Structure.md) | Error code returned by the LoadFontFace function when the source font file appears invalid or improperly formatted. |
| [Invalid\_File](TextCore.LowLevel.FontEngineError.Invalid_File.md) | Error code indicating an invalid font file. |
| [Invalid\_Table](TextCore.LowLevel.FontEngineError.Invalid_Table.md) | Error code indicating failure to load one of the tables of the font file. |
| [Invalid\_Glyph\_Index](TextCore.LowLevel.FontEngineError.Invalid_Glyph_Index.md) | Error code returned by the LoadGlyph function when referencing an invalid or out of range glyph index value. |
| [Invalid\_Character\_Code](TextCore.LowLevel.FontEngineError.Invalid_Character_Code.md) | Error code returned by the LoadGlyph function when referencing an invalid Unicode character value. |
| [Invalid\_Pixel\_Size](TextCore.LowLevel.FontEngineError.Invalid_Pixel_Size.md) | Error code returned by the LoadGlyph or SetFaceSize functions using an invalid pointSize value. |
| [Invalid\_Library](TextCore.LowLevel.FontEngineError.Invalid_Library.md) | Error code indicating failure to initialize the font engine library. |
| [Invalid\_Face](TextCore.LowLevel.FontEngineError.Invalid_Face.md) | Error code indicating an invalid font face. |
| [Invalid\_Library\_or\_Face](TextCore.LowLevel.FontEngineError.Invalid_Library_or_Face.md) | Error code indicating failure to initialize the font engine library and / or successfully load a font face. |
| [Atlas\_Generation\_Cancelled](TextCore.LowLevel.FontEngineError.Atlas_Generation_Cancelled.md) | Error code returned when the FontEngine glyph packing or rendering process has been cancelled. |
| [Invalid\_FontFaceHandle](TextCore.LowLevel.FontEngineError.Invalid_FontFaceHandle.md) | Error code returned when referencing an invalid or uninitialized font face handle. |
| [OpenTypeLayoutLookup\_Mismatch](TextCore.LowLevel.FontEngineError.OpenTypeLayoutLookup_Mismatch.md) | OpenType Layout related errors. |
