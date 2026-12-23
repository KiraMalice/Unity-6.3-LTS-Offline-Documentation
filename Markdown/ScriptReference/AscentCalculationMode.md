---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AscentCalculationMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AscentCalculationMode.html"
source_sha256: afea56d5117334b00f80a5438f9b82576923f92de92d604728045902c0d55f38
---

# AscentCalculationMode

enumeration

## Declaration

```csharp

```

### Description

Method used for calculating a font's ascent.

The ascent is the distance from the baseline to the top of the font. Font designers define this differently within the metrics of various fonts: some fonts will use the bounding box height, some will use cap height, and others will account for diacritics such as accent marks. Because these differences can affect vertical alignment of text, Unity offers multiple methods of determining the ascent value to use internally.  
  
See <https://en.wikipedia.org/wiki/Typeface#Font_metrics> for additional information about ascent and font metrics.

### Properties

| Property | Description |
| --- | --- |
| [Legacy2x](AscentCalculationMode.Legacy2x.md) | Legacy bounding box method. |
| [FaceAscender](AscentCalculationMode.FaceAscender.md) | Ascender method. |
| [FaceBoundingBox](AscentCalculationMode.FaceBoundingBox.md) | Bounding box method. |
