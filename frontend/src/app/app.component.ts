import { Component, OnInit, HostListener } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClientModule } from '@angular/common/http';
import { FormsModule } from '@angular/forms';
import { ApiService } from './services/api.service';

@Component({
    selector: 'app-root',
    standalone: true,
    imports: [CommonModule, HttpClientModule, FormsModule],
    templateUrl: './app.component.html',
    styleUrl: './app.component.css',
    providers: [ApiService]
})
export class AppComponent implements OnInit {
    profile: any = {};
    education: any[] = [];
    experience: any[] = [];
    skills: any = {};
    projects: any[] = [];
    certifications: any[] = [];

    isNavFixed = false;
    activeSection = 'hero';
    mobileMenuOpen = false;

    // Contact form
    contactForm = {
        name: '',
        email: '',
        subject: '',
        message: ''
    };
    contactStatus = '';
    isSubmitting = false;

    // Typing animation
    typedText = '';
    textToType = 'Ingénieur en IA & Data Science';
    typingIndex = 0;

    constructor(private api: ApiService) { }

    ngOnInit() {
        this.loadData();
        this.startTypingAnimation();
    }

    loadData() {
        this.api.getProfile().subscribe(data => this.profile = data);
        this.api.getEducation().subscribe(data => this.education = data);
        this.api.getExperience().subscribe(data => this.experience = data);
        this.api.getSkills().subscribe(data => this.skills = data);
        this.api.getProjects().subscribe(data => this.projects = data);
        this.api.getCertifications().subscribe(data => this.certifications = data);
    }

    startTypingAnimation() {
        const typeChar = () => {
            if (this.typingIndex < this.textToType.length) {
                this.typedText += this.textToType.charAt(this.typingIndex);
                this.typingIndex++;
                setTimeout(typeChar, 100);
            }
        };
        setTimeout(typeChar, 500);
    }

    @HostListener('window:scroll', [])
    onWindowScroll() {
        this.isNavFixed = window.scrollY > 50;

        // Update active section
        const sections = ['hero', 'about', 'skills', 'experience', 'projects', 'certifications', 'contact'];
        for (const section of sections) {
            const el = document.getElementById(section);
            if (el) {
                const rect = el.getBoundingClientRect();
                if (rect.top <= 150 && rect.bottom >= 150) {
                    this.activeSection = section;
                    break;
                }
            }
        }
    }

    scrollTo(sectionId: string) {
        const el = document.getElementById(sectionId);
        if (el) {
            el.scrollIntoView({ behavior: 'smooth' });
        }
        this.mobileMenuOpen = false;
    }

    toggleMobileMenu() {
        this.mobileMenuOpen = !this.mobileMenuOpen;
    }

    submitContact() {
        if (!this.contactForm.name || !this.contactForm.email || !this.contactForm.message) {
            this.contactStatus = 'error';
            return;
        }

        this.isSubmitting = true;
        this.api.sendContact(this.contactForm).subscribe({
            next: () => {
                this.contactStatus = 'success';
                this.contactForm = { name: '', email: '', subject: '', message: '' };
                this.isSubmitting = false;
            },
            error: () => {
                this.contactStatus = 'error';
                this.isSubmitting = false;
            }
        });
    }
}
