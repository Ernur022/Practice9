import pygame
import os


class MusicPlayer:
    def __init__(self, music_folder="music"):
        pygame.mixer.init()

        self.music_folder = music_folder
        self.playlist = []
        self.current_index = 0
        self.is_playing = False
        self.is_stopped = True

        self._load_playlist()

    def _load_playlist(self):
        supported = (".wav", ".mp3", ".ogg")

        if not os.path.isdir(self.music_folder):
            return

        for filename in sorted(os.listdir(self.music_folder)):
            if filename.lower().endswith(supported):
                self.playlist.append(os.path.join(self.music_folder, filename))

    def get_track_name(self, index=None):
        if not self.playlist:
            return "No tracks loaded"
        idx = index if index is not None else self.current_index
        return os.path.splitext(os.path.basename(self.playlist[idx]))[0]

    def get_total_tracks(self):
        return len(self.playlist)

    def play(self):
        if not self.playlist:
            return

        track = self.playlist[self.current_index]
        try:
            pygame.mixer.music.load(track)
            pygame.mixer.music.play()
            self.is_playing = True
            self.is_stopped = False
        except pygame.error:
            pass

    def stop(self):
        pygame.mixer.music.stop()
        self.is_playing = False
        self.is_stopped = True

    def pause_resume(self):
        if self.is_playing:
            pygame.mixer.music.pause()
            self.is_playing = False
        else:
            pygame.mixer.music.unpause()
            self.is_playing = True

    def next_track(self):
        if not self.playlist:
            return
        self.current_index = (self.current_index + 1) % len(self.playlist)
        self.play()

    def prev_track(self):
        if not self.playlist:
            return
        self.current_index = (self.current_index - 1) % len(self.playlist)
        self.play()

    def update(self):
        if self.is_playing and not pygame.mixer.music.get_busy():
            self.next_track()

    def get_position_seconds(self):
        if self.is_playing or not self.is_stopped:
            return max(pygame.mixer.music.get_pos() // 1000, 0)
        return 0

    def get_status(self):
        if self.is_stopped:
            return "Stopped"
        if self.is_playing:
            return "Playing"
        return "Paused"