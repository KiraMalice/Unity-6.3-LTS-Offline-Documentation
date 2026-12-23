---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-Other.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-Other.html"
source_sha256: 311ece374a56948574cc0cab82226ae8d9ef2c365c14648dd4f8bff375971c12
---

# Group commands with the Category block

Use the **Category** block to group commands that set the render state, so that you can “inherit” the grouped rendering state within the block.

For example, your Shader object might have multiple [SubShaders](SL-SubShader.md), each of which requires [blending](SL-Blend.md) set to additive. You can use the Category block for that:

```
Shader "example" {
Category {
    Blend One One
    SubShader {
        // ...
    }
    SubShader {
        // ...
    }
    // ...
}
}
```

The Category block does not have an impact on shader performance; it is essentially the same as copy-pasting the code.
