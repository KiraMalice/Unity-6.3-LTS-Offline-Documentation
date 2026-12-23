---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-HumanTemplate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-HumanTemplate.html"
source_sha256: 985ceee386918c8e1805556320ddd66263f3fcc437e98da3ab81e921a874cf31
---

# Human Template window

A **Human Template** file (`*.ht`) stores a Humanoid bone mapping for a Model that you [saved on the Avatar window](class-Avatar.md#HumanTemplate) in a YAML format:

![A Human Template file in YAML format](../../uploads/Main/classHumanTemplate-YAML.jpg)


A Human Template file in YAML format

The **Human Template** window displays the contents of Human Template files as standard Unity text boxes.

![The Human Template window ](../../uploads/Main/classHumanTemplate-Inspector.png)


The Human Template window

Each grouping represents an entry in the YAML file, with the name of the bone mapping target labelled **First** and the name of the bone in the Model file labelled **Second**.

You can edit most of the values in this file using this property, but Unity instantly updates every change you make to the file. However, you can Undo any changes while this window is active.

HumanTemplate
