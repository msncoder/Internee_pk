
from django.core.management.base import BaseCommand
from main.models import Internship

class Command(BaseCommand):
    help = 'Creates sample internship data'

    def handle(self, *args, **kwargs):
        internships_data = [
            {
                'title': 'Full Stack Web Development Internship',
                'category': 'web',
                'level': 'intermediate',
                'duration': '3 months',
                'description': 'Join our team to work on cutting-edge web applications using React, Django, and PostgreSQL. Learn industry best practices and work on real client projects.',
                'requirements': 'Knowledge of HTML, CSS, JavaScript\nFamiliarity with React or Django\nGood problem-solving skills\nAbility to work in a team'
            },
            {
                'title': 'Mobile App Development (Flutter) Internship',
                'category': 'mobile',
                'level': 'beginner',
                'duration': '4 months',
                'description': 'Learn to build beautiful cross-platform mobile applications using Flutter. Work on e-commerce and social media app projects.',
                'requirements': 'Basic programming knowledge\nFamiliarity with Dart or any OOP language\nPassion for mobile development\nGood communication skills'
            },
            {
                'title': 'Data Science & Analytics Internship',
                'category': 'data',
                'level': 'intermediate',
                'duration': '6 months',
                'description': 'Work with big data, perform analysis, and build predictive models. Use Python, pandas, and machine learning libraries.',
                'requirements': 'Python programming\nStatistics fundamentals\nExperience with pandas, NumPy\nKnowledge of SQL\nAnalytical mindset'
            },
            {
                'title': 'Machine Learning Engineer Internship',
                'category': 'ml',
                'level': 'advanced',
                'duration': '6 months',
                'description': 'Build and deploy machine learning models for production systems. Work with TensorFlow, PyTorch, and cloud platforms.',
                'requirements': 'Strong Python skills\nML fundamentals\nExperience with TensorFlow/PyTorch\nUnderstanding of algorithms\nMath background preferred'
            },
            {
                'title': 'UI/UX Design Internship',
                'category': 'design',
                'level': 'beginner',
                'duration': '3 months',
                'description': 'Create stunning user interfaces and exceptional user experiences. Work with Figma, Adobe XD, and collaborate with developers.',
                'requirements': 'Basic design principles\nFigma or Adobe XD knowledge\nCreative mindset\nPortfolio (preferred)\nCommunication skills'
            },
            {
                'title': 'Digital Marketing Internship',
                'category': 'marketing',
                'level': 'beginner',
                'duration': '3 months',
                'description': 'Learn SEO, social media marketing, content creation, and analytics. Run real campaigns and track results.',
                'requirements': 'Interest in digital marketing\nBasic social media knowledge\nGood writing skills\nAnalytical thinking\nCreativity'
            },
        ]
        
        for data in internships_data:
            internship, created = Internship.objects.get_or_create(
                title=data['title'],
                defaults=data
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created: {internship.title}')
                )
        
        self.stdout.write(
            self.style.SUCCESS('Sample data created successfully!')
        )
