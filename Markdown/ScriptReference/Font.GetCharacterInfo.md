---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font.GetCharacterInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font.GetCharacterInfo.html"
source_sha256: bf8ac26517a952a78c9142792ce834d78d3de58c63d31b706f6e86c7f61c7315
---

# [Font](Font.md).GetCharacterInfo

## Declaration

```csharp
public bool GetCharacterInfo(char ch,
out characterInfo info,
int size = 0,
FontStyle style = FontStyle.Normal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ch | The character you need rendering information for. |
| info | Returns the CharacterInfo struct with the rendering information for the character (if available). |
| size | The size of the character (default value of zero will use font default size). |
| style | The style of the character. |

### Description

Get rendering info for a specific character.

Note: You should only ever need to use this when you want to implement your own text rendering.
If the character `ch` with the specified `size` and `style` is present in the font texture, then this method will
return true, and info will contain the texture placement information for that character. If the character is not
present, this method returns false. If `size` is zero, it will use the default size for the font.  
  
Additional resources: [characterInfo](Font-characterInfo.md). Example at [RequestCharactersInTexture](Font.RequestCharactersInTexture.md).
