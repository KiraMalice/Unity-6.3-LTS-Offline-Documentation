---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.Update.html"
source_sha256: 69fd085101407dd167d74356a7f814023d4081fc9dfe092293eda3f5a9f4cbba
---

# [Tile](WSA.Tile.md).Update

## Declaration

```csharp
public void Update(string xml);
```

## Declaration

```csharp
public void Update(string medium,
string wide,
string large,
string text);
```

### Parameters

| Parameter | Description |
| --- | --- |
| xml | A string containing XML document for new tile look. |
| medium | An `uri` to 150x150 image, shown on medium tile. |
| wide | An `uri` to a 310x150 image to be shown on a wide tile (if such issupported). |
| large | An `uri` to a 310x310 image to be shown on a large tile (if such is supported). |
| text | A text to shown on a tile. |

### Description

Send a notification for tile (update tiles look).

A tile is updated by providing and XML document with new look.
The second version is a convenience method to make tile display image, text or both. At least one of medium and text argumets must be provided, and these two are used to determine whether this is image-only, text-only or image-and-text tile.
Uris ms-appx:/// and ms-appdata://`local` can be used to access local application resources. If uri points to network resource, internet access capability must be enabled in applications manifest.
