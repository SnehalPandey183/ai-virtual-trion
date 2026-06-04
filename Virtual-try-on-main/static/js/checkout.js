const PRODUCTS = {
    necklaces: [
        { id: 'Necklace11', name: 'Silver Choker', price: 'Rs. 2,500', thumbnail: 'static/images/Necklace11.png', type: 'necklaces' },
        { id: 'Necklace12', name: 'Royal Gold Choker', price: 'Rs. 5,800', thumbnail: 'static/images/Necklace12.png', type: 'necklaces' },
        { id: 'Necklace13', name: 'Emerald Pearl Choker', price: 'Rs. 8,400', thumbnail: 'static/images/Necklace13.png', type: 'necklaces' },
        { id: 'Necklace14', name: 'Elegant Silver Pendant', price: 'Rs. 1,800', thumbnail: 'static/images/Necklace14.png', type: 'necklaces' },
        { id: 'Necklace15', name: 'Grand Bridal Necklace', price: 'Rs. 12,500', thumbnail: 'static/images/Necklace15.png', type: 'necklaces' },
        { id: 'Necklace16', name: 'Classic Gold Chain', price: 'Rs. 3,200', thumbnail: 'static/images/Necklace16.png', type: 'necklaces' },
        { id: 'Necklace17', name: 'Modern Gold Choker', price: 'Rs. 4,500', thumbnail: 'static/images/Necklace17.png', type: 'necklaces' },
        { id: 'Necklace18', name: 'Delicate Gold Chain', price: 'Rs. 2,100', thumbnail: 'static/images/Necklace18.png', type: 'necklaces' },
        { id: 'Necklace19', name: 'Bohemian Beaded Choker', price: 'Rs. 1,400', thumbnail: 'static/images/Necklace19.png', type: 'necklaces' }
    ],
    earrings: [
        { id: 'Earrings21', name: 'Kundan Gold Jhumkas', price: 'Rs. 2,900', thumbnail: 'static/images/Earrings21.png', type: 'earrings' },
        { id: 'Earrings22', name: 'Classic Diamond Studs', price: 'Rs. 6,800', thumbnail: 'static/images/Earrings22.png', type: 'earrings' },
        { id: 'Earrings23', name: 'Teardrop Crystal Studs', price: 'Rs. 3,500', thumbnail: 'static/images/Earrings23.png', type: 'earrings' },
        { id: 'Earrings24', name: 'Gold Drop Earrings', price: 'Rs. 4,200', thumbnail: 'static/images/Earrings24.png', type: 'earrings' },
        { id: 'Earrings25', name: 'Elegant Pearl Drops', price: 'Rs. 3,200', thumbnail: 'static/images/Earrings25.png', type: 'earrings' },
        { id: 'Earrings26', name: 'Modern Geometric Studs', price: 'Rs. 1,950', thumbnail: 'static/images/Earrings26.png', type: 'earrings' },
        { id: 'Earrings27', name: 'Boho Tassel Earrings', price: 'Rs. 1,500', thumbnail: 'static/images/Earrings27.png', type: 'earrings' }
    ],
    tiaras: [
        { id: 'Tiaras31', name: 'Crystal Queen Tiara', price: 'Rs. 7,800', thumbnail: 'static/images/Tiaras31.png', type: 'tiaras' },
        { id: 'Tiaras32', name: 'Delicate Floral Tiara', price: 'Rs. 3,500', thumbnail: 'static/images/Tiaras32.png', type: 'tiaras' },
        { id: 'Tiaras33', name: 'Princess Pearl Tiara', price: 'Rs. 5,400', thumbnail: 'static/images/Tiaras33.png', type: 'tiaras' },
        { id: 'Tiaras34', name: 'Golden Laurel Crown', price: 'Rs. 6,200', thumbnail: 'static/images/Tiaras34.png', type: 'tiaras' },
        { id: 'Tiaras35', name: 'Royal Sapphire Crown', price: 'Rs. 11,800', thumbnail: 'static/images/Tiaras35.png', type: 'tiaras' },
        { id: 'Tiaras36', name: 'Chic Sun Hat', price: 'Rs. 2,400', thumbnail: 'static/images/Tiaras36.png', type: 'tiaras' },
        { id: 'Tiaras37', name: 'Classic Fedora Hat', price: 'Rs. 2,950', thumbnail: 'static/images/Tiaras37.png', type: 'tiaras' },
        { id: 'Tiaras38', name: 'Gothic Black Tiara', price: 'Rs. 5,900', thumbnail: 'static/images/Tiaras38.png', type: 'tiaras' },
        { id: 'Tiaras39', name: 'Bohemian Flower Crown', price: 'Rs. 1,990', thumbnail: 'static/images/Tiaras39.png', type: 'tiaras' }
    ],
    apparel: [
        { id: 'Tops41', name: 'Casual Orange Tee', price: 'Rs. 1,200', thumbnail: 'static/images/Tops41.png', type: 'apparel' },
        { id: 'Tops42', name: 'Designer Pink Top', price: 'Rs. 1,950', thumbnail: 'static/images/Tops42.png', type: 'apparel' },
        { id: 'Tops43', name: 'Classic Black Shirt', price: 'Rs. 2,100', thumbnail: 'static/images/Tops43.png', type: 'apparel' },
        { id: 'Tops44', name: 'Elegant Emerald Top', price: 'Rs. 2,800', thumbnail: 'static/images/Tops44.png', type: 'apparel' },
        { id: 'Tops45', name: 'Royal Blue Silk Top', price: 'Rs. 3,900', thumbnail: 'static/images/Tops45.png', type: 'apparel' },
        { id: 'Tops46', name: 'Chic Floral Blouse', price: 'Rs. 1,990', thumbnail: 'static/images/Tops46.png', type: 'apparel' },
        { id: 'Tops47', name: 'Casual Denim Shirt', price: 'Rs. 2,400', thumbnail: 'static/images/Tops47.jpg', type: 'apparel' },
        { id: 'Tops48', name: 'Golden Sequin Top', price: 'Rs. 3,600', thumbnail: 'static/images/Tops48.png', type: 'apparel' },
        { id: 'Tops49', name: 'Classic White Polo', price: 'Rs. 1,650', thumbnail: 'static/images/Tops49.png', type: 'apparel' }
    ],
    goggles: [
        { id: 'Sunglasses61', name: 'Classic Aviators', price: 'Rs. 3,200', thumbnail: 'static/images/Sunglasses61.png', type: 'goggles' },
        { id: 'Sunglasses62', name: 'Cat-Eye Sunglasses', price: 'Rs. 2,900', thumbnail: 'static/images/Sunglasses62.png', type: 'goggles' },
        { id: 'Sunglasses63', name: 'Retro Round Sunglasses', price: 'Rs. 2,100', thumbnail: 'static/images/Sunglasses63.png', type: 'goggles' },
        { id: 'Sunglasses64', name: 'Modern Wayfarers', price: 'Rs. 2,700', thumbnail: 'static/images/Sunglasses64.png', type: 'goggles' },
        { id: 'Sunglasses65', name: 'Sporty Wrap Goggles', price: 'Rs. 3,400', thumbnail: 'static/images/Sunglasses65.png', type: 'goggles' },
        { id: 'Sunglasses66', name: 'Oversized Hexagonal', price: 'Rs. 4,100', thumbnail: 'static/images/Sunglasses66.png', type: 'goggles' },
        { id: 'Sunglasses67', name: 'Steampunk Goggles', price: 'Rs. 5,200', thumbnail: 'static/images/Sunglasses67.png', type: 'goggles' },
        { id: 'Sunglasses68', name: 'Cyberpunk Neon Visor', price: 'Rs. 6,400', thumbnail: 'static/images/Sunglasses68.png', type: 'goggles' },
        { id: 'Sunglasses69', name: 'Elegant Golden Rimmed', price: 'Rs. 4,500', thumbnail: 'static/images/Sunglasses69.png', type: 'goggles' }
    ]
};

const DOM = {
    video: document.getElementById('videoElement'),
    processedFrame: document.getElementById('processedFrame'),
    captureButton: document.getElementById('captureButton'),
    downloadButton: document.getElementById('downloadButton'),
    clearButton: document.getElementById('clearButton'),
    liveModeToggle: document.getElementById('liveModeToggle'),
    errorMessage: document.getElementById('error-message'),
    statusText: document.getElementById('statusText'),
    statusDot: document.getElementById('statusDot'),
    sidebarGrid: document.getElementById('sidebarGrid'),
    sidebarTabs: document.querySelectorAll('.sidebar-tab-btn'),
    activeItemOverlay: document.getElementById('activeItemOverlay'),
    activeItemName: document.getElementById('activeItemName'),
    activeItemPrice: document.getElementById('activeItemPrice'),
    threeCanvas: document.getElementById('threeOverlay')
};

class ThreeOverlay {
    constructor(canvas) {
        this.canvas = canvas;
        this.renderer = null;
        this.scene = null;
        this.camera = null;
        this.accessory = null;
        this.accessoryType = null;
        this.width = 640;
        this.height = 480;
    }

    syncSize(targetElement) {
        if (!this.canvas || !targetElement) {
            return;
        }

        const rect = targetElement.getBoundingClientRect();
        const width = Math.round(rect.width);
        const height = Math.round(rect.height);
        if (width <= 0 || height <= 0) {
            return;
        }

        this.canvas.style.width = `${width}px`;
        this.canvas.style.height = `${height}px`;
        this.width = width;
        this.height = height;

        const dpr = window.devicePixelRatio || 1;
        this.renderer.setPixelRatio(dpr);
        this.renderer.setSize(width, height, false);
        if (this.camera) {
            this.camera.left = 0;
            this.camera.right = width;
            this.camera.top = 0;
            this.camera.bottom = height;
            this.camera.updateProjectionMatrix();
        }
    }

    init() {
        this.width = Math.max(this.canvas.clientWidth, 640);
        this.height = Math.max(this.canvas.clientHeight, 480);
        this.renderer = new THREE.WebGLRenderer({ canvas: this.canvas, alpha: true, antialias: true });
        this.renderer.setPixelRatio(window.devicePixelRatio);
        this.renderer.setSize(this.width, this.height, false);
        this.scene = new THREE.Scene();
        this.camera = new THREE.OrthographicCamera(0, this.width, 0, this.height, -1000, 1000);
        this.scene.add(new THREE.AmbientLight(0xffffff, 0.75));

        const keyLight = new THREE.DirectionalLight(0xffffff, 0.85);
        keyLight.position.set(0, -150, 200);
        this.scene.add(keyLight);

        const fillLight = new THREE.DirectionalLight(0xffffff, 0.45);
        fillLight.position.set(100, 100, 120);
        this.scene.add(fillLight);

        window.addEventListener('resize', () => this.onResize());
        requestAnimationFrame((time) => this.render(time));
    }

    onResize() {
        this.width = this.canvas.clientWidth;
        this.height = this.canvas.clientHeight;
        this.camera.right = this.width;
        this.camera.bottom = this.height;
        this.camera.updateProjectionMatrix();
        this.renderer.setSize(this.width, this.height, false);
    }

    clearAccessory() {
        if (this.accessory) {
            this.scene.remove(this.accessory);
            this.accessory = null;
            this.accessoryType = null;
        }
    }

    setAccessory(type) {
        this.clearAccessory();
        this.accessoryType = type;
        if (!type) {
            return;
        }
        if (type === 'glasses3d') {
            this.accessory = this.createGlassesModel();
        } else if (type === 'jewelry3d') {
            this.accessory = this.createJewelryModel();
        } else if (type === 'animated') {
            this.accessory = this.createAnimatedModel();
        }
        if (this.accessory) {
            this.scene.add(this.accessory);
        }
    }

    createGlassesModel() {
        const frames = new THREE.Group();
        const metal = new THREE.MeshPhysicalMaterial({ color: 0x242424, metalness: 1.0, roughness: 0.15, clearcoat: 0.9, clearcoatRoughness: 0.05 });
        const lens = new THREE.MeshPhysicalMaterial({ color: 0x406e9c, metalness: 0.1, roughness: 0.1, transparent: true, opacity: 0.2, transmission: 0.9, clearcoat: 0.6 });

        const outerShape = new THREE.Mesh(new THREE.TorusGeometry(32, 5, 24, 120), metal);
        outerShape.rotation.y = Math.PI / 2;
        outerShape.position.set(-44, 0, 0);
        const outerShape2 = outerShape.clone();
        outerShape2.position.set(44, 0, 0);

        const bridge = new THREE.Mesh(new THREE.BoxGeometry(24, 8, 8), metal);
        bridge.position.set(0, 0, 0);

        const leftLens = new THREE.Mesh(new THREE.BoxGeometry(52, 32, 4), lens);
        leftLens.position.set(-44, 0, -3);

        const rightLens = leftLens.clone();
        rightLens.position.set(44, 0, -3);

        frames.add(outerShape, outerShape2, bridge, leftLens, rightLens);
        return frames;
    }

    createJewelryModel() {
        const group = new THREE.Group();
        const gold = new THREE.MeshPhysicalMaterial({ color: 0xffd568, metalness: 1.0, roughness: 0.08, clearcoat: 0.95, clearcoatRoughness: 0.02 });
        const diamond = new THREE.MeshPhysicalMaterial({ color: 0xffffff, metalness: 0.0, roughness: 0.05, transmission: 1.0, transparent: true, opacity: 0.85, ior: 2.4, clearcoat: 1.0, clearcoatRoughness: 0.02 });

        const necklace = new THREE.Group();
        const chainRadius = 90;
        for (let i = 0; i < 18; i += 1) {
            const segment = new THREE.Mesh(new THREE.TorusGeometry(7, 2.4, 16, 24), gold);
            const theta = (Math.PI * 1.65 * i) / 18;
            segment.rotation.x = Math.PI / 2;
            segment.rotation.y = theta;
            segment.position.set(Math.cos(theta) * chainRadius, Math.sin(theta) * 8 + 18, Math.sin(theta) * 3);
            necklace.add(segment);
        }
        group.add(necklace);

        const pendantBail = new THREE.Mesh(new THREE.CylinderGeometry(2.8, 2.8, 10, 16), gold);
        pendantBail.rotation.x = Math.PI / 2;
        pendantBail.position.set(0, -18, 3);

        const pendant = new THREE.Mesh(new THREE.OctahedronGeometry(12, 0), diamond);
        pendant.position.set(0, -28, 0);
        group.add(pendantBail, pendant);

        const earringHook = new THREE.Mesh(new THREE.TorusGeometry(5, 1.6, 12, 20, Math.PI), gold);
        earringHook.rotation.z = Math.PI / 2;
        earringHook.position.set(-72, -4, 0);
        const earringGemLeft = new THREE.Mesh(new THREE.OctahedronGeometry(8, 0), diamond);
        earringGemLeft.position.set(-72, -14, 0);

        const earringHookRight = earringHook.clone();
        earringHookRight.position.set(72, -4, 0);
        const earringGemRight = earringGemLeft.clone();
        earringGemRight.position.set(72, -14, 0);

        group.add(earringHook, earringGemLeft, earringHookRight, earringGemRight);
        return group;
    }

    createAnimatedModel() {
        const group = new THREE.Group();
        const glow = new THREE.MeshStandardMaterial({ color: 0x7c3aed, emissive: 0x7c3aed, emissiveIntensity: 2.2, transparent: true, opacity: 0.35, roughness: 0.2 });
        const ring = new THREE.Mesh(new THREE.TorusGeometry(110, 6, 24, 120), glow);
        ring.rotation.x = Math.PI / 2;
        const crystal = new THREE.Mesh(new THREE.OctahedronGeometry(10, 0), new THREE.MeshPhysicalMaterial({ color: 0xfbbf24, metalness: 0.3, roughness: 0.08, clearcoat: 0.8, transmission: 0.65, transparent: true, opacity: 0.9 }));
        crystal.position.set(0, 0, 22);
        group.add(ring, crystal);
        group.userData.animate = (time) => {
            ring.rotation.y = time * 0.0008;
            crystal.position.x = Math.cos(time * 0.0012) * 18;
            crystal.position.y = Math.sin(time * 0.0014) * 10;
        };
        return group;
    }

    computeScreenPosition(point) {
        return { x: point[0], y: point[1] };
    }

    updatePose(result) {
        if (!this.accessory || !result || !result.landmarks) {
            return;
        }

        const landmarks = result.landmarks;
        const leftEye = landmarks[36];
        const rightEye = landmarks[45];
        const nose = landmarks[30];
        const leftEar = result.left_ear || [(landmarks[2][0] + landmarks[3][0]) / 2, (landmarks[2][1] + landmarks[3][1]) / 2];
        const rightEar = result.right_ear || [(landmarks[14][0] + landmarks[13][0]) / 2, (landmarks[14][1] + landmarks[13][1]) / 2];

        const eyeDistance = Math.hypot(rightEye[0] - leftEye[0], rightEye[1] - leftEye[1]);
        const scaleFactor = ((this.width / 640) + (this.height / 480)) / 2;
        let position = { x: (leftEye[0] + rightEye[0]) / 2, y: (leftEye[1] + rightEye[1]) / 2 };
        let scale = (eyeDistance / 120) * scaleFactor;

        if (this.accessoryType === 'jewelry3d') {
            position = { x: (leftEar[0] + rightEar[0]) / 2, y: (leftEar[1] + rightEar[1]) / 2 + eyeDistance * 0.5 };
            scale *= 1.3;
        } else if (this.accessoryType === 'animated') {
            position = { x: nose[0], y: nose[1] - eyeDistance * 0.85 };
            scale *= 1.35;
        }

        const screenX = position.x * (this.width / 640);
        const screenY = position.y * (this.height / 480);

        this.accessory.position.set(screenX, screenY, 0);
        this.accessory.scale.setScalar(Math.max(scale, 0.08));

        if (result.rotation_matrix && result.rotation_matrix.length === 9) {
            const rm = result.rotation_matrix;
            const matrix = new THREE.Matrix4();
            matrix.set(
                rm[0], rm[1], rm[2], 0,
                rm[3], rm[4], rm[5], 0,
                rm[6], rm[7], rm[8], 0,
                0, 0, 0, 1
            );
            matrix.multiply(new THREE.Matrix4().makeRotationX(Math.PI));
            this.accessory.setRotationFromMatrix(matrix);
        }
    }

    render(time) {
        requestAnimationFrame((timestamp) => this.render(timestamp));
        if (this.accessory && this.accessory.userData.animate) {
            this.accessory.userData.animate(time);
        }
        this.renderer.render(this.scene, this.camera);
    }
}

class MirrorTryOnApp {
    constructor() {
        this.video = DOM.video;
        this.processedFrame = DOM.processedFrame;
        this.captureButton = DOM.captureButton;
        this.downloadButton = DOM.downloadButton;
        this.clearButton = DOM.clearButton;
        this.liveModeToggle = DOM.liveModeToggle;
        this.errorMessage = DOM.errorMessage;
        this.statusText = DOM.statusText;
        this.statusDot = DOM.statusDot;
        this.sidebarGrid = DOM.sidebarGrid;
        this.sidebarTabs = Array.from(DOM.sidebarTabs);
        this.activeItemOverlay = DOM.activeItemOverlay;
        this.activeItemName = DOM.activeItemName;
        this.activeItemPrice = DOM.activeItemPrice;
        this.threeOverlay = new ThreeOverlay(DOM.threeCanvas);
        this.isRealTime = true;
        this.isProcessing = false;
        this.currentAccessory = null;
        this.currentCategory = 'necklaces';
        this.frameCanvas = document.createElement('canvas');
        this.frameContext = this.frameCanvas.getContext('2d');
    }

    async init() {
        this.threeOverlay.init();
        this.attachEvents();

        // Parse selected accessory from URL
        const pathParts = window.location.pathname.split('/');
        const urlFileParam = pathParts[pathParts.length - 1];
        if (urlFileParam && urlFileParam !== 'checkout.html' && urlFileParam !== 'tryon') {
            const normalizedId = urlFileParam.split(',').pop().split('.')[0];
            // Find the product in PRODUCTS
            let matchedItem = null;
            for (const cat in PRODUCTS) {
                const found = PRODUCTS[cat].find(p => p.id === normalizedId);
                if (found) {
                    matchedItem = found;
                    break;
                }
            }
            if (matchedItem) {
                this.currentCategory = matchedItem.type;
                this.currentAccessory = matchedItem;
            }
        }

        // Render sidebar catalog
        this.renderCatalog(this.currentCategory);
        
        // Update active tab styling
        this.sidebarTabs.forEach(button => {
            if (button.dataset.tab === this.currentCategory) {
                button.classList.add('active');
            } else {
                button.classList.remove('active');
            }
        });

        if (this.currentAccessory) {
            // Find the card and mark active
            setTimeout(() => {
                const cards = this.sidebarGrid.querySelectorAll('.sidebar-item-card');
                cards.forEach(card => {
                    if (card.dataset.id === this.currentAccessory.id) {
                        card.classList.add('active');
                        if (this.currentAccessory.type === 'animated') {
                            this.threeOverlay.setAccessory(this.currentAccessory.type);
                        }
                    }
                });
            }, 150);
        }

        this.updateActiveUI();

        this.processedFrame.addEventListener('load', () => {
            this.threeOverlay.syncSize(this.processedFrame);
        });

        window.addEventListener('resize', () => {
            this.threeOverlay.syncSize(this.processedFrame);
        });

        await this.startCamera();
    }

    attachEvents() {
        this.sidebarTabs.forEach(tab => {
            tab.addEventListener('click', () => {
                this.sidebarTabs.forEach(button => button.classList.remove('active'));
                tab.classList.add('active');
                this.currentCategory = tab.dataset.tab;
                this.renderCatalog(this.currentCategory);
            });
        });

        // Add event listeners to lipstick shade buttons
        const lipstickButtons = document.querySelectorAll('.lipstick-shade-btn');
        lipstickButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                lipstickButtons.forEach(b => {
                    b.classList.remove('active');
                    b.style.border = '2px solid transparent';
                });
                btn.classList.add('active');
                btn.style.border = '2px solid var(--gold)';
                if (!this.isRealTime) {
                    this.sendFrame();
                }
            });
        });

        this.captureButton.addEventListener('click', () => {
            this.captureButton.disabled = true;
            this.captureButton.textContent = 'Reflecting...';
            this.sendFrame();
            setTimeout(() => {
                this.captureButton.disabled = false;
                this.captureButton.textContent = 'Capture Mirror Look';
            }, 900);
        });

        this.downloadButton.addEventListener('click', () => {
            const link = document.createElement('a');
            link.href = this.processedFrame.src;
            link.download = 'premium-tryon.jpg';
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
        });

        this.clearButton.addEventListener('click', () => {
            this.currentAccessory = null;
            this.threeOverlay.setAccessory(null);
            this.sidebarGrid.querySelectorAll('.sidebar-item-card').forEach(card => card.classList.remove('active'));
            this.updateActiveUI();
            if (!this.isRealTime) {
                this.sendFrame();
            }
        });

        this.liveModeToggle.addEventListener('change', (event) => {
            this.isRealTime = event.target.checked;
            if (this.isRealTime) {
                this.statusText.textContent = 'Mirror Live';
                this.statusDot.classList.add('active');
                this.captureButton.disabled = true;
                this.sendFrame();
            } else {
                this.statusText.textContent = 'Mirror Paused';
                this.statusDot.classList.remove('active');
                this.captureButton.disabled = false;
            }
        });
    }

    async startCamera() {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ video: { width: 640, height: 480 } });
            this.video.srcObject = stream;
            this.video.play();
            this.errorMessage.textContent = '';
            this.captureButton.disabled = false;
            this.frameCanvas.width = 640;
            this.frameCanvas.height = 480;
            this.threeOverlay.syncSize(this.processedFrame);
            setTimeout(() => this.sendFrame(), 800);
        } catch (error) {
            console.error('Camera startup failed', error);
            this.errorMessage.textContent = 'Camera access denied. Please allow permissions and reload.';
        }
    }

    renderCatalog(category) {
        this.sidebarGrid.innerHTML = '';
        const items = PRODUCTS[category] || [];
        items.forEach(item => {
            const card = document.createElement('div');
            card.className = 'sidebar-item-card';
            card.dataset.id = item.id;
            card.dataset.type = item.type;
            card.innerHTML = `
                <img src="/${item.thumbnail}" class="sidebar-item-img" alt="${item.name}">
                <div class="sidebar-item-name">${item.name}</div>
                <div class="sidebar-item-price">${item.price}</div>
            `;
            if (this.currentAccessory && item.id === this.currentAccessory.id) {
                card.classList.add('active');
            }
            card.addEventListener('click', () => this.selectAccessory(item, card));
            this.sidebarGrid.appendChild(card);
        });
    }

    selectAccessory(item, card) {
        this.sidebarGrid.querySelectorAll('.sidebar-item-card').forEach(node => node.classList.remove('active'));
        card.classList.add('active');
        this.currentAccessory = item;
        
        // Only run Three.js overlay for animated custom shaders/shapes
        if (item.type === 'animated') {
            this.threeOverlay.setAccessory(item.type);
        } else {
            this.threeOverlay.setAccessory(null);
        }
        
        this.updateActiveUI();
        if (!this.isRealTime) {
            this.sendFrame();
        }
    }

    updateActiveUI() {
        if (this.currentAccessory) {
            this.activeItemName.textContent = this.currentAccessory.name;
            this.activeItemPrice.textContent = this.currentAccessory.price;
            this.activeItemOverlay.style.display = 'flex';
        } else {
            this.activeItemOverlay.style.display = 'none';
        }
    }

    async captureFrameBlob() {
        this.frameContext.drawImage(this.video, 0, 0, this.frameCanvas.width, this.frameCanvas.height);
        return new Promise((resolve) => this.frameCanvas.toBlob(resolve, 'image/jpeg', 0.85));
    }

    async requestLandmarks(blob) {
        const formData = new FormData();
        formData.append('frame', blob);
        try {
            const response = await fetch('/landmarks', { method: 'POST', body: formData });
            if (!response.ok) {
                return null;
            }
            const data = await response.json();
            return data.result || null;
        } catch (err) {
            console.error('Landmarks fetch failed', err);
            return null;
        }
    }

    async sendFrame() {
        if (this.isProcessing || this.video.paused || this.video.ended || !this.video.srcObject) {
            if (this.isRealTime && !this.isProcessing) {
                requestAnimationFrame(() => this.sendFrame());
            }
            return;
        }

        this.isProcessing = true;
        document.getElementById('loading').style.display = this.isRealTime ? 'none' : 'block';
        const blob = await this.captureFrameBlob();
        if (!blob) {
            this.isProcessing = false;
            if (this.isRealTime) requestAnimationFrame(() => this.sendFrame());
            return;
        }

        // Get active lipstick shade
        const activeLipstickBtn = document.querySelector('.lipstick-shade-btn.active');
        const lipstickColor = activeLipstickBtn ? activeLipstickBtn.dataset.color : 'none';

        // Check if we render using backend OpenCV (for standard 2D PNG assets) or client-side Three.js (for animated 3D shapes)
        if (this.currentAccessory && this.currentAccessory.type !== 'animated') {
            const formData = new FormData();
            formData.append('frame', blob);
            formData.append('json_data', JSON.stringify({
                file_path: this.currentAccessory.thumbnail,
                lipstick_color: lipstickColor
            }));

            try {
                const response = await fetch('/upload_frame', { method: 'POST', body: formData });
                if (response.ok) {
                    const data = await response.json();
                    if (data.image) {
                        this.processedFrame.src = 'data:image/jpeg;base64,' + data.image;
                        this.errorMessage.textContent = '';
                        this.downloadButton.disabled = false;
                    }
                } else {
                    this.errorMessage.textContent = 'Face not aligned. Move into the mirror.';
                }
            } catch (err) {
                console.error('Frame upload failed', err);
            }
        } else {
            // Animated overlay or no accessory
            const frameUrl = URL.createObjectURL(blob);
            this.processedFrame.onload = () => URL.revokeObjectURL(frameUrl);
            this.processedFrame.src = frameUrl;

            if (this.currentAccessory && this.currentAccessory.type === 'animated') {
                const result = await this.requestLandmarks(blob);
                if (result) {
                    this.errorMessage.textContent = '';
                    this.downloadButton.disabled = false;
                    this.threeOverlay.updatePose(result);
                } else {
                    this.errorMessage.textContent = 'Face not aligned. Move into the mirror.';
                }
            } else {
                // No accessory selected, but lipstick might be applied
                if (lipstickColor !== 'none') {
                    const formData = new FormData();
                    formData.append('frame', blob);
                    formData.append('json_data', JSON.stringify({
                        file_path: '',
                        lipstick_color: lipstickColor
                    }));

                    try {
                        const response = await fetch('/upload_frame', { method: 'POST', body: formData });
                        if (response.ok) {
                            const data = await response.json();
                            if (data.image) {
                                this.processedFrame.src = 'data:image/jpeg;base64,' + data.image;
                            }
                        }
                    } catch (err) {
                        console.error('Lipstick render failed', err);
                    }
                } else {
                    this.downloadButton.disabled = true;
                    this.threeOverlay.clearAccessory();
                }
            }
        }

        this.isProcessing = false;
        document.getElementById('loading').style.display = 'none';
        if (this.isRealTime) {
            requestAnimationFrame(() => this.sendFrame());
        }
    }
}

window.addEventListener('DOMContentLoaded', () => {
    const app = new MirrorTryOnApp();
    app.init();
});
