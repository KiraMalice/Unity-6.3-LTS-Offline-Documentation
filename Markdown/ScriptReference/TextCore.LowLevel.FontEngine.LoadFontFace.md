---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextCore.LowLevel.FontEngine.LoadFontFace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextCore.LowLevel.FontEngine.LoadFontFace.html"
source_sha256: 4bf0031314ed075d31a3fe6a8913b636edf2abb6d5d3114a451d645b726eeb16
---

# [FontEngine](TextCore.LowLevel.FontEngine.md).LoadFontFace

## Declaration

```csharp
public static TextCore.LowLevel.FontEngineError LoadFontFace(Font font);
```

## Declaration

```csharp
public static TextCore.LowLevel.FontEngineError LoadFontFace(Font font,
int pointSize);
```

## Declaration

```csharp
public static TextCore.LowLevel.FontEngineError LoadFontFace(string filePath);
```

## Declaration

```csharp
public static TextCore.LowLevel.FontEngineError LoadFontFace(string filePath,
int pointSize);
```

## Declaration

```csharp
public static TextCore.LowLevel.FontEngineError LoadFontFace(byte[] sourceFontFile);
```

## Declaration

```csharp
public static TextCore.LowLevel.FontEngineError LoadFontFace(byte[] sourceFontFile,
int pointSize);
```

## Declaration

```csharp
public static TextCore.LowLevel.FontEngineError LoadFontFace(string familyName,
string styleName);
```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| filePath | The path of the source font file relative to the project. |
| pointSize | The point size used to scale the font face. |
| sourceFontFile | The byte array that contains the source font file. |
| font | The font to load the data from. The Unity font must be set to Dynamic mode with Include Font Data selected. |
| faceIndex | The face index of the font face to load. When the font file is a TrueType collection (.TTC), this specifies the face index of the font face to load. If the font file is a TrueType Font (.TTF) or OpenType Font (.OTF) file, the face index is always zero (0). |
| familyName | The family name of the font face to load. |
| styleName | The style name of the font face to load. |

### Returns

**FontEngineError**
A value of zero (0) if the font face was loaded successfully.

### Description

Load a source font file.
