---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/stp/stp-enable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/stp/stp-enable.html"
source_sha256: 2b912e50905ac82a559c9b785f0d53ecd1d0fad65b06ef207d5a71b770f75f21
---

# Enable Spatial-Temporal Post-processing in URP

To enable STP in the Universal Render Pipeline (URP):

1. Select the active URP asset in the Project window.
2. In the Inspector, go to **Quality** > **Upscaling Filter**, and select **Spatial-Temporal Post-Processing**.

STP remains active when **Render Scale** is set to **1.0** as it applies temporal anti-aliasing (TAA) to the final rendered output.

**Note**: STP is not compatible with **Dynamic Resolution** in URP, only with **Render Scale**.
