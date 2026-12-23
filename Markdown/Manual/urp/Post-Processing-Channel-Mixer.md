---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/Post-Processing-Channel-Mixer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/Post-Processing-Channel-Mixer.html"
source_sha256: bc57df8355435e2b85e0f76ba9d1b8b546b3fa2c4d6fe5d474540fc969fc2e1b
---

# Channel Mixer Volume Override reference for URP

The Channel Mixer effect modifies the influence of each input color channel on the overall mix of the output channel. For example, if you increase the influence of the green channel on the overall mix of the red channel, all areas of the final image that are green (including neutral/monochrome) tint to a more reddish hue.

## Properties

### Output channels

Before you modify the influence of each input channel, you must select the output color channel to influence. To do this, click the button for the channel that you want to set the influence for.

| **Property** | **Description** |
| --- | --- |
| **Red** | Use the slider to set the influence of the red channel on the selected output channel. |
| **Green** | Use the slider to set the influence of the green channel on the selected output channel. |
| **Blue** | Use the slider to set the influence of the blue channel on the selected output channel. |
