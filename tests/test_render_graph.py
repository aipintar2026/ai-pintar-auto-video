import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from engine.production_pipeline import ffmpeg_render

class RenderGraphTests(unittest.TestCase):
    def test_avatar_and_music_input_indices_and_maps(self):
        with tempfile.TemporaryDirectory() as td:
            t=Path(td)
            clips=[t/'clip1.mp4',t/'clip2.mp4']
            narration=t/'voice.mp3'; avatar=t/'avatar.mp4'; music=t/'music.mp3'
            subtitle=t/'captions.srt'; ass=t/'captions.ass'; out=t/'out.mp4'
            for p in clips+[narration,avatar,music,subtitle,ass]: p.write_bytes(b'')
            captured={}
            def fake_run(cmd,**kwargs): captured['cmd']=cmd
            with patch('engine.production_pipeline._duration',return_value=36), patch('engine.production_pipeline.subprocess.run',side_effect=fake_run):
                ffmpeg_render(clips,narration,subtitle,out,music=music,avatar=avatar)
            cmd=captured['cmd']; graph=cmd[cmd.index('-filter_complex')+1]
            self.assertIn('[3:v]',graph); self.assertIn('[4:a]',graph)
            self.assertEqual(cmd[cmd.index('-map')+1],'[vout]')
            self.assertEqual(cmd[cmd.index('-map')+3],'[aout]')
            self.assertIn('[voice][music]amix',graph)

    def test_avatar_without_music_maps_narration(self):
        with tempfile.TemporaryDirectory() as td:
            t=Path(td); clips=[t/'clip.mp4']; narration=t/'voice.mp3'; avatar=t/'avatar.mp4'
            subtitle=t/'captions.srt'; ass=t/'captions.ass'; out=t/'out.mp4'
            for p in clips+[narration,avatar,subtitle,ass]: p.write_bytes(b'')
            captured={}
            with patch('engine.production_pipeline._duration',return_value=36), patch('engine.production_pipeline.subprocess.run',side_effect=lambda cmd,**kwargs: captured.setdefault('cmd',cmd)):
                ffmpeg_render(clips,narration,subtitle,out,avatar=avatar)
            cmd=captured['cmd']; graph=cmd[cmd.index('-filter_complex')+1]
            self.assertEqual(cmd[cmd.index('-map')+3],'1:a')
            self.assertIn('[2:v]',graph)

if __name__=='__main__': unittest.main()