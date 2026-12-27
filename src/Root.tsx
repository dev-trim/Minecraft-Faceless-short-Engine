import React from "react";
import { Composition } from "remotion";
import { McPreview, McPreviewDefaults } from "./minecraft/McPreview";
import { McShort, McShortDefaults, mcShortMetadata } from "./minecraft/McShort";

export const Root: React.FC = () => (
  <>
    <Composition
      id="McPreview"
      component={McPreview}
      durationInFrames={60}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{ ...McPreviewDefaults, dir: "mc-preview/demo/demo-yard", camera: "wide" }}
    />

    <Composition
      id="McDemo"
      component={McShort}
      durationInFrames={300}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{ ...McShortDefaults, base: "mc-preview/demo/short", tail: 0 }}
      calculateMetadata={mcShortMetadata}
    />

    <Composition
      id="MinecraftSecrets"
      component={McShort}
      durationInFrames={1621}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{ ...McShortDefaults, base: "mc-preview/minecraft-secrets/short", tail: 0 }}
      calculateMetadata={mcShortMetadata}
    />

    <Composition
      id="MinecraftSecrets-60"
      component={McShort}
      durationInFrames={3242}
      fps={60}
      width={1080}
      height={1920}
      defaultProps={{ ...McShortDefaults, base: "mc-preview/minecraft-secrets/short", tail: 0, outFps: 60 }}
      calculateMetadata={mcShortMetadata}
    />
    <Composition id="SkyblockTest" component={McShort} durationInFrames={450} fps={30}
      width={1080} height={1920}
      defaultProps={{ ...McShortDefaults, base: "mc-preview/skyblock-test/short", tail: 0 }}
      calculateMetadata={mcShortMetadata} />
  </>
);