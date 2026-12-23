---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarSlider-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarSlider-ctor.html"
source_sha256: 73a2bebd53276af24430654b69045598a9d05b3d4b033e8c90911f18effd53b4
---

# MainToolbarSlider Constructor

## Declaration

```csharp
public MainToolbarSlider(Toolbars.MainToolbarContent content,
float value,
float minValue,
float maxValue,
Action<float> valueChanged);
```

## Declaration

```csharp
public MainToolbarSlider(Toolbars.MainToolbarContent content,
float value,
float minValue,
float maxValue,
Action<float> valueChanged,
bool rounded);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The visual content of the slider. |
| value | The default value of the slider. |
| minValue | The start value of the slider, it must be lower than the end value. |
| maxValue | The end value of the slider, it must to be higher than the end value. |
| rounded | Set to true if the slider should only have values rounded to the closest int value. |
| valueChanged | The callback that receives the new value of the slider when the user changes it. |

### Description

Specify the content and function of a main toolbar slider.
