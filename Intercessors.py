import random
from datetime import datetime

class IntercessorsTikTokPromoter:
    """
    Social Media Promoter for 'Intercessors' Book
    Generates TikTok short video scripts focusing on romantic moments
    between Richard and Aksah
    """
    
    def __init__(self):
        self.book_title = "Intercessors"
        self.characters = ["Richard", "Aksah"]
        self.romantic_themes = [
            "Finding love against the odds",
            "Faith tested by prejudice",
            "Two hearts, one prayer",
            "Love in the shadow of judgment",
            "Prayer warriors united in love",
            "Breaking chains of prejudice"
        ]
        
        self.romantic_moments = [
            "Richard and Aksah share a quiet moment of prayer together",
            "A stolen glance during church group intercession",
            "Aksah comforting Richard after facing prejudice",
            "Richard defending Aksah's faith and love",
            "Late night phone calls discussing faith and feelings",
            "Holding hands during spiritual warfare prayers",
            "Dancing together in secret, away from judgment",
            "A vulnerable conversation about their faith and love",
            "Standing together against the Soul Merchant Sect",
            "Finding sanctuary in each other's faith"
        ]
        
        self.video_hooks = [
            "They didn't expect to find love here...",
            "Two believers. One prejudice. Endless love.",
            "Prayer warriors battling more than spiritual darkness",
            "Love isn't supposed to look like this... or is it?",
            "They chose faith AND love. Watch what happens.",
            "Not all love stories are welcomed in church",
            "Their prayers became their promise",
            "Fighting a cult AND their church's judgment",
            "Two young Christians. One impossible love.",
            "Intercessors don't just battle demons..."
        ]
        
        self.dialogue_snippets = [
            '"Your faith makes you beautiful." - Richard to Aksah',
            '"We\'re stronger together in prayer." - Aksah',
            '"I don\'t care what they say about us." - Richard',
            '"Our love is our intercession." - Aksah',
            '"They can judge us, but they can\'t judge this." - Richard',
            '"Praying for you is easier than breathing." - Aksah',
            '"You\'re my greatest answered prayer." - Richard',
            '"Together, we\'re unstoppable." - Aksah'
        ]
    
    def generate_video_script(self):
        """Generate a complete TikTok video script"""
        hook = random.choice(self.video_hooks)
        moment = random.choice(self.romantic_moments)
        dialogue = random.choice(self.dialogue_snippets)
        theme = random.choice(self.romantic_themes)
        
        script = f"""
╔════════════════════════════════════════════════════════════╗
║           INTERCESSORS - TIKTOK VIDEO SCRIPT               ║
╚════════════════════════════════════════════════════════════╝

📱 PLATFORM: TikTok (15-60 seconds)
🎬 THEME: {theme}
⏰ GENERATED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

─── HOOK (0-3 seconds) ───
{hook}

─── SCENE DESCRIPTION (3-25 seconds) ───
{moment}

─── DIALOGUE (25-50 seconds) ───
{dialogue}

─── CALL TO ACTION (50-60 seconds) ───
"Read Intercessors - A love story that defies judgment.
Where prayer becomes power and love becomes prayer."

📚 Book: {self.book_title}
❤️ Characters: {self.characters[0]} & {self.characters[1]}
#Intercessors #RomanceBooks #ChristianFiction #BookTok #RichardAndAksah
"""
        return script
    
    def generate_teaser_batch(self, num_teasers=3):
        """Generate multiple video script teasers"""
        batch = f"""
╔════════════════════════════════════════════════════════════╗
║        INTERCESSORS - TIKTOK CONTENT BATCH ({num_teasers})           ║
╚════════════════════════════════════════════════════════════╝

"""
        for i in range(num_teasers):
            batch += f"\n{{'─' * 60}}\n📹 SCRIPT #{i+1}\n{{'─' * 60}}\n"
            batch += self.generate_video_script()
        
        return batch
    
    def get_trending_angles(self):
        """Get trending TikTok content angles for the book"""
        angles = [
            "✨ 'POV: Your love is your greatest prayer' - Romantic moment edit",
            "🙏 'POV: You're battling a cult AND church judgment' - Action/drama angle",
            "💔 'Things they don't tell you about faith and love' - Educational angle",
            "🎬 'Richard and Aksah's love story in 60 seconds' - Cinematic teaser",
            "❓ 'Would you choose love over your church?' - Discussion starter",
            "⚡ 'Prayer warriors fighting more than demons' - Action highlight",
            "💕 'Love looks different when faith is involved' - Soft romantic angle",
            "🔥 'The Soul Merchant Sect doesn't stand a chance' - Conflict angle"
        ]
        return "\n".join(angles)
    
    def interactive_menu(self):
        """Interactive menu for content generation"""
        while True:
            print("""
╔════════════════════════════════════��═══════════════════════╗
║     INTERCESSORS - TIKTOK SOCIAL MEDIA PROMOTER            ║
╚════════════════════════════════════════════════════════════╝

1. Generate Single Video Script
2. Generate Batch (3 Scripts)
3. View Trending Content Angles
4. Exit

Choose an option (1-4): """)
            
            choice = input().strip()
            
            if choice == "1":
                print(self.generate_video_script())
                input("\nPress Enter to continue...")
            elif choice == "2":
                print(self.generate_teaser_batch(3))
                input("\nPress Enter to continue...")
            elif choice == "3":
                print("\n" + "="*60)
                print("TRENDING TIKTOK CONTENT ANGLES FOR INTERCESSORS")
                print("="*60)
                print(self.get_trending_angles())
                print("="*60)
                input("\nPress Enter to continue...")
            elif choice == "4":
                print("\n✨ Thank you for using Intercessors TikTok Promoter! ✨")
                break
            else:
                print("Invalid choice. Please try again.")

def main():
    """Main function"""
    promoter = IntercessorsTikTokPromoter()
    promoter.interactive_menu()

if __name__ == "__main__":
    main()
